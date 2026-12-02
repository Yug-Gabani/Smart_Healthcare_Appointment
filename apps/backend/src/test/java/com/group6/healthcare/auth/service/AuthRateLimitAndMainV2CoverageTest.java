package com.group6.healthcare.auth.service;

import com.group6.healthcare.auth.controller.AuthController;
import com.group6.healthcare.auth.dto.LoginRequest;
import com.group6.healthcare.auth.entity.PasswordResetToken;
import com.group6.healthcare.auth.repository.PasswordResetTokenRepository;
import com.group6.healthcare.auth.repository.RefreshTokenRepository;
import com.group6.healthcare.clinic.dto.ReplaceScheduleRequest;
import com.group6.healthcare.clinic.dto.ScheduleTemplateDto;
import com.group6.healthcare.clinic.entity.AppointmentWindow;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorScheduleTemplate;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.entity.Hospital;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.AppointmentWindowRepository;
import com.group6.healthcare.clinic.repository.DoctorLeaveRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.HospitalRepository;
import com.group6.healthcare.clinic.seed.ClinicSeedRunner;
import com.group6.healthcare.clinic.service.DoctorProfileService;
import com.group6.healthcare.clinic.service.DoctorService;
import com.group6.healthcare.clinic.service.SlotGeneratorService;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.common.exception.RateLimitExceededException;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import jakarta.mail.Address;
import jakarta.mail.Session;
import jakarta.mail.internet.MimeMessage;
import org.junit.jupiter.api.Test;
import org.mockito.Mockito;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ValueOperations;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mail.javamail.JavaMailSenderImpl;
import org.springframework.mock.web.MockHttpServletRequest;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.util.ReflectionTestUtils;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.time.Instant;
import java.time.LocalDate;
import java.time.LocalTime;
import java.time.OffsetDateTime;
import java.time.ZoneId;
import java.util.HexFormat;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.Properties;
import java.util.Set;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class AuthRateLimitAndMainV2CoverageTest {

    private AuthRateLimitService newLimiter() {
        AuthRateLimitService rl = new AuthRateLimitService();
        ReflectionTestUtils.setField(rl, "loginMaxFailedAttempts", 5);
        ReflectionTestUtils.setField(rl, "loginLockoutMinutes", 15);
        ReflectionTestUtils.setField(rl, "loginIpMaxAttempts", 2);
        ReflectionTestUtils.setField(rl, "loginIpWindowMinutes", 15);
        ReflectionTestUtils.setField(rl, "resetMaxPerEmail", 1);
        ReflectionTestUtils.setField(rl, "resetMaxPerIp", 1);
        ReflectionTestUtils.setField(rl, "resetWindowMinutes", 1);
        return rl;
    }

    @Test
    void coversAuthRateLimitServiceInMemoryRedisAndEvictionPaths() {
        AuthRateLimitService rl = newLimiter();

        // Null / blank normalization & formatWait variants
        rl.checkLoginAllowed(null, null);
        rl.checkLoginAllowed("  ", "   ");
        rl.recordLoginFailure(null);
        rl.recordLoginFailure("   ");
        rl.recordLoginSuccess(null);
        rl.recordLoginSuccess(" ");
        rl.checkPasswordResetAllowed(null, null);
        rl.checkPasswordResetAllowed("", "");

        assertThat((String) ReflectionTestUtils.invokeMethod(rl, "formatWait", 30L)).isEqualTo("30 seconds");
        assertThat((String) ReflectionTestUtils.invokeMethod(rl, "formatWait", 60L)).isEqualTo("1 minute");
        assertThat((String) ReflectionTestUtils.invokeMethod(rl, "formatWait", 121L)).isEqualTo("3 minutes");

        // Email lockout & IP limit
        for (int i = 0; i < 5; i++) {
            rl.recordLoginFailure("Lock@Example.com");
        }
        assertThatThrownBy(() -> rl.checkLoginAllowed("lock@example.com", "10.0.0.1"))
                .isInstanceOf(RateLimitExceededException.class);
        rl.recordLoginSuccess("lock@example.com");

        rl.checkLoginAllowed("a@example.com", "10.0.0.2");
        rl.checkLoginAllowed("a@example.com", "10.0.0.2");
        assertThatThrownBy(() -> rl.checkLoginAllowed("a@example.com", "10.0.0.2"))
                .isInstanceOf(RateLimitExceededException.class);

        // Password reset email + IP limit
        rl.checkPasswordResetAllowed("pw@example.com", "10.0.0.3");
        assertThatThrownBy(() -> rl.checkPasswordResetAllowed("pw@example.com", "10.0.0.4"))
                .isInstanceOf(RateLimitExceededException.class);
        assertThatThrownBy(() -> rl.checkPasswordResetAllowed("pw2@example.com", "10.0.0.3"))
                .isInstanceOf(RateLimitExceededException.class);

        // Expired local counter paths & >5000 eviction
        @SuppressWarnings("unchecked")
        Map<String, Object> localStore = (Map<String, Object>) ReflectionTestUtils.getField(rl, "localStore");
        rl.clearAll();
        rl.recordLoginFailure("expired@e.com");
        // Replace entry with an already-expired LocalCounter via constructor reflection
        Object existing = localStore.get("auth:rl:login:email:expired@e.com");
        ReflectionTestUtils.setField(existing, "expiresAt", Instant.now().minusSeconds(10));
        rl.checkLoginAllowed("expired@e.com", null); // getCount removes expired
        rl.recordLoginFailure("expired2@e.com");
        Object existing2 = localStore.get("auth:rl:login:email:expired2@e.com");
        ReflectionTestUtils.setField(existing2, "expiresAt", Instant.now().minusSeconds(10));
        rl.recordLoginFailure("expired2@e.com"); // increment recomputes expired slot

        // Missing & expired getRemainingSeconds
        long remMissing = ReflectionTestUtils.invokeMethod(rl, "getRemainingSeconds", "missing:key", 42L);
        assertThat(remMissing).isEqualTo(42L);
        Object expiredForRem = ReflectionTestUtils.getField(rl, "localStore");
        @SuppressWarnings("unchecked")
        Map<String, Object> storeMap = (Map<String, Object>) expiredForRem;
        storeMap.put("rem:expired", storeMap.values().iterator().next());
        Object lc = storeMap.get("rem:expired");
        ReflectionTestUtils.setField(lc, "expiresAt", Instant.now().minusSeconds(5));
        long remExp = ReflectionTestUtils.invokeMethod(rl, "getRemainingSeconds", "rem:expired", 99L);
        assertThat(remExp).isEqualTo(99L);
        ReflectionTestUtils.setField(lc, "expiresAt", Instant.now().plusSeconds(120));
        long remPos = ReflectionTestUtils.invokeMethod(rl, "getRemainingSeconds", "rem:expired", 99L);
        assertThat(remPos).isPositive();

        // Populate >5000 entries to exercise evictExpiredIfNeeded
        try {
            var ctor = lc.getClass().getDeclaredConstructor(long.class, Instant.class);
            ctor.setAccessible(true);
            Instant past = Instant.now().minusSeconds(5);
            for (int i = 0; i < 5005; i++) {
                storeMap.put("bulk:" + i, ctor.newInstance(1L, past));
            }
        } catch (Exception e) {
            throw new RuntimeException(e);
        }
        rl.recordLoginFailure("trigger-evict@e.com");
        assertThat(storeMap.size()).isLessThan(100);

        // Redis online + error fallback paths
        StringRedisTemplate redis = mock(StringRedisTemplate.class);
        @SuppressWarnings("unchecked")
        ValueOperations<String, String> ops = mock(ValueOperations.class);
        when(redis.opsForValue()).thenReturn(ops);
        ReflectionTestUtils.setField(rl, "redisTemplate", redis);

        when(ops.get(anyString())).thenReturn("2").thenReturn(null);
        when(ops.increment(anyString())).thenReturn(1L).thenReturn(2L).thenReturn(null);
        when(redis.getExpire(anyString())).thenReturn(15L).thenReturn(0L).thenReturn(null);
        when(redis.keys("auth:rl:*")).thenReturn(Set.of("k1")).thenReturn(Set.of()).thenReturn(null);

        rl.checkLoginAllowed("redis@e.com", "9.9.9.9");
        rl.recordLoginFailure("redis@e.com");
        rl.recordLoginSuccess("redis@e.com");
        long rem1 = ReflectionTestUtils.invokeMethod(rl, "getRemainingSeconds", "k", 10L);
        long rem2 = ReflectionTestUtils.invokeMethod(rl, "getRemainingSeconds", "k", 10L);
        long rem3 = ReflectionTestUtils.invokeMethod(rl, "getRemainingSeconds", "k", 10L);
        assertThat(rem1).isEqualTo(15L);
        assertThat(rem2).isEqualTo(10L);
        assertThat(rem3).isEqualTo(10L);
        when(ops.get("k")).thenReturn("2").thenReturn(null);
        long gc1 = ReflectionTestUtils.invokeMethod(rl, "getCount", "k");
        long gc2 = ReflectionTestUtils.invokeMethod(rl, "getCount", "k");
        assertThat(gc1).isEqualTo(2L);
        assertThat(gc2).isEqualTo(0L);
        rl.clearAll();
        rl.clearAll();
        rl.clearAll();

        // Redis exceptions fall back silently to in-memory
        when(ops.get(anyString())).thenThrow(new RuntimeException("redis down"));
        when(ops.increment(anyString())).thenThrow(new RuntimeException("redis down"));
        when(redis.getExpire(anyString())).thenThrow(new RuntimeException("redis down"));
        when(redis.keys("auth:rl:*")).thenThrow(new RuntimeException("redis down"));
        when(redis.delete(anyString())).thenThrow(new RuntimeException("redis down"));

        rl.checkLoginAllowed("fb@e.com", "8.8.8.8");
        rl.recordLoginFailure("fb@e.com");
        rl.recordLoginSuccess("fb@e.com");
        assertThat((Long) ReflectionTestUtils.invokeMethod(rl, "getRemainingSeconds", "missing", 12L)).isEqualTo(12L);
        rl.clearAll();
    }

    @Test
    void coversAuthEmailPasswordResetAuthControllerAndAuthServiceBranches() throws Exception {
        User u = User.builder().id(UUID.randomUUID()).email("u@e.com").fullName("Asha Rao").enabled(true).build();

        // AuthEmailService: offline log + SMTP OTP/reset + setFrom fallback + catch
        AuthEmailService emailSvc = new AuthEmailService();
        ReflectionTestUtils.setField(emailSvc, "mailUsername", "");
        ReflectionTestUtils.setField(emailSvc, "mailFrom", "no-reply@pulsecare.app");
        ReflectionTestUtils.setField(emailSvc, "appBaseUrl", "http://localhost:5173/");
        ReflectionTestUtils.setField(emailSvc, "productName", "PulseCare");
        emailSvc.sendPasswordResetOtpEmail(u, "123456", 10);

        JavaMailSender mailSender = mock(JavaMailSender.class);
        ReflectionTestUtils.setField(emailSvc, "mailSender", mailSender);
        emailSvc.sendPasswordResetOtpEmail(u, "123456", 10); // blank username

        MimeMessage spyMsg = Mockito.spy(new MimeMessage((Session) null));
        doThrow(new jakarta.mail.MessagingException("personal fail")).doNothing()
                .when(spyMsg).setFrom(any(Address.class));
        when(mailSender.createMimeMessage()).thenReturn(spyMsg);
        ReflectionTestUtils.setField(emailSvc, "mailUsername", "smtp@e.com");
        ReflectionTestUtils.setField(emailSvc, "mailFrom", "custom@e.com");
        emailSvc.sendPasswordResetEmail(u, "tok", 60);
        emailSvc.sendPasswordResetOtpEmail(u, "654321", 10);

        ReflectionTestUtils.setField(emailSvc, "mailFrom", " ");
        User nullNameUser = User.builder().id(UUID.randomUUID()).email("n@e.com").fullName(null).enabled(true).build();
        when(mailSender.createMimeMessage()).thenReturn(new JavaMailSenderImpl().createMimeMessage());
        emailSvc.sendPasswordResetOtpEmail(nullNameUser, "111222", 10);
        doThrow(new RuntimeException("smtp down")).when(mailSender).send(any(MimeMessage.class));
        ReflectionTestUtils.setField(emailSvc, "mailFrom", "no-reply@pulsecare.app");
        emailSvc.sendPasswordResetOtpEmail(u, "000111", 10);

        // PasswordResetService OTP (Redis + TTL + fallback) & instant reset error branches
        UserRepository userRepo = mock(UserRepository.class);
        PasswordResetTokenRepository tokRepo = mock(PasswordResetTokenRepository.class);
        RefreshTokenRepository rtRepo = mock(RefreshTokenRepository.class);
        PasswordEncoder encoder = mock(PasswordEncoder.class);
        AuthEmailService aesMock = mock(AuthEmailService.class);
        PasswordResetService prSvc = new PasswordResetService(userRepo, tokRepo, rtRepo, encoder, aesMock);
        ReflectionTestUtils.setField(prSvc, "validityMinutes", 60);
        ReflectionTestUtils.setField(prSvc, "otpValidityMinutes", 10);
        ReflectionTestUtils.setField(prSvc, "otpMaxAttempts", 5);

        prSvc.requestOtpReset(null);
        prSvc.requestOtpReset("   ");
        when(userRepo.findByEmailIgnoreCase("missing@e.com")).thenReturn(Optional.empty());
        prSvc.requestOtpReset("missing@e.com");
        User disabled = User.builder().id(UUID.randomUUID()).email("off@e.com").enabled(false).isDeleted(false).build();
        when(userRepo.findByEmailIgnoreCase("off@e.com")).thenReturn(Optional.of(disabled));
        prSvc.requestOtpReset("off@e.com");
        User deleted = User.builder().id(UUID.randomUUID()).email("del@e.com").enabled(true).isDeleted(true).build();
        when(userRepo.findByEmailIgnoreCase("del@e.com")).thenReturn(Optional.of(deleted));
        prSvc.requestOtpReset("del@e.com");

        assertThatThrownBy(() -> prSvc.verifyOtp(null, "123456")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> prSvc.verifyOtp("off@e.com", " ")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> prSvc.verifyOtp("off@e.com", "123456")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> prSvc.verifyOtp("del@e.com", "123456")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> prSvc.confirmOtpReset(null, "123456", "New#1234")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> prSvc.confirmOtpReset("off@e.com", " ", "New#1234")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> prSvc.confirmOtpReset("off@e.com", "123456", "New#1234")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> prSvc.confirmOtpReset("del@e.com", "123456", "New#1234")).isInstanceOf(BusinessRuleException.class);

        // Local fallback expired OTP + user deactivated before confirmOtpReset + >5000 local eviction
        when(userRepo.findByEmailIgnoreCase("u@e.com")).thenReturn(Optional.of(u));
        prSvc.requestOtpReset("u@e.com");
        var otpCaptor = org.mockito.ArgumentCaptor.forClass(String.class);
        verify(aesMock).sendPasswordResetOtpEmail(eq(u), otpCaptor.capture(), eq(10));
        String issuedOtp = otpCaptor.getValue();

        // Wrong OTP attempts exhaust max attempts (5) in local fallback
        for (int i = 0; i < 5; i++) {
            String wrong = "000000".equals(issuedOtp) ? "111111" : "000000";
            assertThatThrownBy(() -> prSvc.verifyOtp("u@e.com", wrong)).isInstanceOf(BusinessRuleException.class);
        }
        assertThatThrownBy(() -> prSvc.verifyOtp("u@e.com", issuedOtp)).isInstanceOf(BusinessRuleException.class);

        // Local expired entry is discarded cleanly
        prSvc.requestOtpReset("u@e.com");
        @SuppressWarnings("unchecked")
        Map<String, Object> localOtpMap = (Map<String, Object>) ReflectionTestUtils.getField(prSvc, "localOtpStore");
        Object otpEntry = localOtpMap.get("auth:pwd-otp:u@e.com");
        var otpCtor = otpEntry.getClass().getDeclaredConstructor(String.class, int.class, Instant.class);
        otpCtor.setAccessible(true);
        localOtpMap.put("auth:pwd-otp:u@e.com", otpCtor.newInstance("expiredhash", 0, Instant.now().minusSeconds(5)));
        assertThatThrownBy(() -> prSvc.verifyOtp("u@e.com", "123456")).isInstanceOf(BusinessRuleException.class);

        // Valid OTP in local fallback, then user turns disabled/missing before confirm
        prSvc.requestOtpReset("u@e.com");
        verify(aesMock, Mockito.times(3)).sendPasswordResetOtpEmail(eq(u), otpCaptor.capture(), eq(10));
        String latestOtp = otpCaptor.getValue();
        when(userRepo.findByEmailIgnoreCase("u@e.com")).thenReturn(Optional.of(disabled)).thenReturn(Optional.of(u));
        assertThatThrownBy(() -> prSvc.confirmOtpReset("u@e.com", latestOtp, "New#1234")).isInstanceOf(BusinessRuleException.class);
        when(userRepo.findByEmailIgnoreCase("u@e.com")).thenReturn(Optional.of(deleted)).thenReturn(Optional.of(u));
        assertThatThrownBy(() -> prSvc.confirmOtpReset("u@e.com", latestOtp, "New#1234")).isInstanceOf(BusinessRuleException.class);

        // >5000 local eviction
        Instant pastOtp = Instant.now().minusSeconds(5);
        for (int i = 0; i < 5005; i++) {
            localOtpMap.put("otp:bulk:" + i, otpCtor.newInstance("h", 0, pastOtp));
        }
        when(userRepo.findByEmailIgnoreCase("u@e.com")).thenReturn(Optional.of(u));
        prSvc.requestOtpReset("u@e.com");
        assertThat(localOtpMap.size()).isLessThan(100);

        // Redis-backed OTP store: hit, malformed payload, TTL preservation, max-attempts delete, and Redis error fallback
        StringRedisTemplate otpRedis = mock(StringRedisTemplate.class);
        @SuppressWarnings("unchecked")
        ValueOperations<String, String> otpOps = mock(ValueOperations.class);
        when(otpRedis.opsForValue()).thenReturn(otpOps);
        ReflectionTestUtils.setField(prSvc, "redisTemplate", otpRedis);
        prSvc.requestOtpReset("u@e.com");
        verify(otpOps, Mockito.atLeastOnce()).set(eq("auth:pwd-otp:u@e.com"), anyString(), any(java.time.Duration.class));

        String validRedisHash = HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256")
                .digest("u@e.com:654321".getBytes(StandardCharsets.UTF_8)));
        when(otpOps.get("auth:pwd-otp:u@e.com"))
                .thenReturn(null)
                .thenReturn("malformed")
                .thenReturn(":0")
                .thenReturn("abc:")
                .thenReturn(validRedisHash + ":0")
                .thenReturn(validRedisHash + ":0")
                .thenReturn(validRedisHash + ":4");
        when(otpRedis.getExpire("auth:pwd-otp:u@e.com")).thenReturn(300L).thenReturn(-1L).thenReturn(null);
        assertThatThrownBy(() -> prSvc.verifyOtp("u@e.com", "654321")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> prSvc.verifyOtp("u@e.com", "654321")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> prSvc.verifyOtp("u@e.com", "654321")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> prSvc.verifyOtp("u@e.com", "654321")).isInstanceOf(BusinessRuleException.class);
        prSvc.verifyOtp("u@e.com", "654321"); // hit
        assertThatThrownBy(() -> prSvc.verifyOtp("u@e.com", "000000")).isInstanceOf(BusinessRuleException.class); // attempt 1
        assertThatThrownBy(() -> prSvc.verifyOtp("u@e.com", "000000")).isInstanceOf(BusinessRuleException.class); // attempt 5 -> delete
        verify(otpRedis, Mockito.atLeastOnce()).delete("auth:pwd-otp:u@e.com");

        // Redis failure fallback on set/get/delete
        Mockito.doThrow(new RuntimeException("redis down")).when(otpOps).set(anyString(), anyString(), any(java.time.Duration.class));
        when(otpOps.get(anyString())).thenThrow(new RuntimeException("redis down"));
        when(otpRedis.delete(anyString())).thenThrow(new RuntimeException("redis down"));
        prSvc.requestOtpReset("u@e.com");
        assertThatThrownBy(() -> prSvc.verifyOtp("u@e.com", "wrong1")).isInstanceOf(BusinessRuleException.class);
        ReflectionTestUtils.setField(prSvc, "redisTemplate", null);
        ReflectionTestUtils.invokeMethod(prSvc, "updateOtpAttempts", "u@e.com", "h", 1, null);
        ReflectionTestUtils.invokeMethod(prSvc, "deleteOtp", "");

        ReflectionTestUtils.setField(prSvc, "instantResetEnabled", false);
        assertThatThrownBy(() -> prSvc.instantReset("u@e.com", "New#1234")).isInstanceOf(BusinessRuleException.class);
        ReflectionTestUtils.setField(prSvc, "instantResetEnabled", true);
        assertThatThrownBy(() -> prSvc.instantReset("off@e.com", "New#1234")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> prSvc.instantReset("del@e.com", "New#1234")).isInstanceOf(BusinessRuleException.class);

        // AuthService 1-arg login delegation & AuthController extractClientIp branches
        AuthRateLimitService rlMock = mock(AuthRateLimitService.class);
        when(encoder.matches("pw", "h")).thenReturn(true);
        User loginUser = User.builder().id(u.getId()).email("u@e.com").passwordHash("h").role(Role.PATIENT).enabled(true).build();
        when(userRepo.findByEmailIgnoreCase("u@e.com")).thenReturn(Optional.of(loginUser));
        JwtService jwtMock = mock(JwtService.class);
        when(jwtMock.generateAccessToken(any())).thenReturn("acc");
        when(jwtMock.refreshTokenValidityDays()).thenReturn(7L);
        when(jwtMock.accessTokenValiditySeconds()).thenReturn(900L);
        AuthService authSvc = new AuthService(userRepo, rtRepo, mock(DoctorRepository.class), encoder, jwtMock, rlMock);
        assertThat(authSvc.login(new LoginRequest("u@e.com", "pw")).accessToken()).isEqualTo("acc");

        AuthController ctrl = new AuthController(authSvc, prSvc, rlMock, userRepo);
        MockHttpServletRequest rMulti = new MockHttpServletRequest();
        rMulti.addHeader("X-Forwarded-For", "1.2.3.4, 5.6.7.8");
        ctrl.login(new LoginRequest("u@e.com", "pw"), rMulti);
        MockHttpServletRequest rSingle = new MockHttpServletRequest();
        rSingle.addHeader("X-Forwarded-For", "1.2.3.4");
        ctrl.login(new LoginRequest("u@e.com", "pw"), rSingle);
        MockHttpServletRequest rBlank = new MockHttpServletRequest();
        rBlank.addHeader("X-Forwarded-For", "   ");
        ctrl.login(new LoginRequest("u@e.com", "pw"), rBlank);
    }

    @Test
    void coversSlotGeneratorDoctorProfileDoctorServiceAndSeedBranches() {
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorScheduleTemplateRepository tplRepo = mock(DoctorScheduleTemplateRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        DoctorLeaveRepository leaveRepo = mock(DoctorLeaveRepository.class);
        AppointmentWindowRepository winRepo = mock(AppointmentWindowRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        UserNotificationService notifSvc = mock(UserNotificationService.class);

        UUID docId = UUID.randomUUID();
        UUID userId = UUID.randomUUID();
        SlotGeneratorService slotGen = new SlotGeneratorService(tplRepo, slotRepo, leaveRepo);

        // ensureHorizon: empty templates, latestOpt in past, latestOpt future within horizon, latestOpt past horizon
        when(tplRepo.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(docId)).thenReturn(List.of());
        assertThat(slotGen.ensureHorizon(docId, 10)).isZero();

        DoctorScheduleTemplate tmpl = DoctorScheduleTemplate.builder()
                .doctorId(docId)
                .dayOfWeek(LocalDate.now(ZoneId.of("Asia/Kolkata")).plusDays(3).getDayOfWeek().getValue())
                .startTime(LocalTime.of(9, 0))
                .endTime(LocalTime.of(9, 30))
                .slotDurationMinutes(30)
                .build();
        when(tplRepo.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(docId)).thenReturn(List.of(tmpl));
        when(leaveRepo.findOverlappingLeaves(any(), any(), any())).thenReturn(List.of());

        when(slotRepo.findLatestActiveSlotAt(docId)).thenReturn(Optional.of(OffsetDateTime.now().minusDays(1)));
        when(slotRepo.findByDoctorIdAndSlotAt(eq(docId), any()))
                .thenReturn(Optional.of(DoctorSlot.builder().doctorId(docId).active(false).build()));
        assertThat(slotGen.ensureHorizon(docId, 5)).isGreaterThanOrEqualTo(0);

        when(slotRepo.findLatestActiveSlotAt(docId)).thenReturn(Optional.of(OffsetDateTime.now().plusDays(1)));
        assertThat(slotGen.ensureHorizon(docId, 5)).isGreaterThanOrEqualTo(0);

        when(slotRepo.findLatestActiveSlotAt(docId)).thenReturn(Optional.of(OffsetDateTime.now().plusDays(20)));
        assertThat(slotGen.ensureHorizon(docId, 5)).isZero();

        assertThat((Integer) ReflectionTestUtils.invokeMethod(
                slotGen, "generateRange", docId, List.of(tmpl), ZoneId.of("UTC"), OffsetDateTime.now(), LocalDate.now(), 0))
                .isZero();
        ReflectionTestUtils.setField(slotGen, "clinicTimezone", "   ");
        assertThat((ZoneId) ReflectionTestUtils.invokeMethod(slotGen, "resolveClinicZone")).isEqualTo(ZoneId.of("Asia/Kolkata"));
        ReflectionTestUtils.setField(slotGen, "clinicTimezone", null);
        assertThat((ZoneId) ReflectionTestUtils.invokeMethod(slotGen, "resolveClinicZone")).isEqualTo(ZoneId.of("Asia/Kolkata"));

        // DoctorProfileService branches
        DoctorProfileService dps = new DoctorProfileService(docRepo, tplRepo, slotRepo, leaveRepo, slotGen);
        ReflectionTestUtils.setField(dps, "clinicTimezone", " ");
        Doctor doc = Doctor.builder()
                .id(docId).userId(userId).fullName("Dr S").specialty(null).status(DoctorStatus.SUSPENDED).build();
        when(docRepo.findByUserId(userId)).thenReturn(Optional.of(doc));
        when(docRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        when(tplRepo.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(docId)).thenReturn(List.of());

        // notifyAdminsOfResubmission with userRepo null & exception catch
        dps.resubmitForReview(userId);
        doc.setStatus(DoctorStatus.SUSPENDED);
        ReflectionTestUtils.setField(dps, "userRepository", userRepo);
        ReflectionTestUtils.setField(dps, "notificationService", notifSvc);
        when(userRepo.findByRole(Role.ADMIN)).thenThrow(new RuntimeException("db err"));
        dps.resubmitForReview(userId);
        doc.setStatus(DoctorStatus.APPROVED);

        assertThatThrownBy(() -> dps.replaceSchedule(userId, new ReplaceScheduleRequest(
                List.of(new ScheduleTemplateDto(null, 1, LocalTime.of(9, 0), LocalTime.of(10, 0), 25)))))
                .isInstanceOf(BusinessRuleException.class);

        OffsetDateTime future = OffsetDateTime.now().plusDays(2);
        when(leaveRepo.isDoctorOnLeave(eq(docId), any())).thenReturn(false);
        when(slotRepo.findByDoctorIdAndSlotAt(docId, future))
                .thenReturn(Optional.of(DoctorSlot.builder().doctorId(docId).slotAt(future).active(false).build()))
                .thenReturn(Optional.of(DoctorSlot.builder().doctorId(docId).slotAt(future).active(true).build()));
        when(slotRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        assertThat(dps.addAdHocSlot(userId, future).isActive()).isTrue();
        assertThatThrownBy(() -> dps.addAdHocSlot(userId, future)).isInstanceOf(ConflictException.class);

        UUID slotId = UUID.randomUUID();
        ReflectionTestUtils.setField(dps, "appointmentRepository", apptRepo);
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(DoctorSlot.builder().id(slotId).doctorId(docId).booked(false).build()));
        when(apptRepo.existsLiveBySlotId(slotId)).thenReturn(true).thenReturn(false);
        assertThatThrownBy(() -> dps.deleteSlot(userId, slotId)).isInstanceOf(BusinessRuleException.class);
        when(apptRepo.existsBySlotId(slotId)).thenReturn(true);
        dps.deleteSlot(userId, slotId);

        // DoctorService branches
        DoctorService ds = new DoctorService(docRepo, slotRepo, winRepo);
        ReflectionTestUtils.setField(ds, "templateRepository", tplRepo);
        ReflectionTestUtils.setField(ds, "slotGenerator", slotGen);
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        OffsetDateTime hour = OffsetDateTime.now().plusDays(1).withMinute(0).withSecond(0).withNano(0);
        when(slotRepo.findActiveSlotsBetween(eq(docId), any(), any())).thenReturn(List.of(
                DoctorSlot.builder().id(UUID.randomUUID()).doctorId(docId).slotAt(hour).booked(true).build()));
        when(winRepo.findByDoctorIdAndWindowStartBetweenOrderByWindowStart(eq(docId), any(), any()))
                .thenReturn(List.of(
                        AppointmentWindow.builder().windowStart(hour).capacity(6).bookedCount(1).build(),
                        AppointmentWindow.builder().windowStart(hour).capacity(6).bookedCount(2).build()));
        assertThat(ds.listOpenSlots(docId)).hasSize(1);
        assertThat(ds.listOpenSlots(docId).get(0).booked()).isTrue();

        when(docRepo.findApprovedOrderByRatingDescFullNameAsc()).thenReturn(List.of(doc));
        when(tplRepo.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(docId)).thenReturn(List.of());
        ds.replenishAllApprovedDoctors();
        when(tplRepo.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(docId)).thenReturn(List.of(tmpl));
        when(slotRepo.findOpenSlots(eq(docId), any())).thenReturn(java.util.Collections.nCopies(24, new DoctorSlot()));
        ds.replenishAllApprovedDoctors();
        ReflectionTestUtils.setField(ds, "templateRepository", null);
        ds.replenishForwardSlots(doc);

        // ClinicSeedRunner seedSlotsFor when empty
        Doctor completeDoc = Doctor.builder().id(docId).userId(userId).hospitalId(UUID.randomUUID()).reviewCount(18)
                .fullName("Dr. Aarav Mehta, MD").hospital("PulseCare Flagship Hospital").build();
        when(slotRepo.findOpenSlots(eq(docId), any())).thenReturn(List.of());
        SlotGeneratorService sgMock = mock(SlotGeneratorService.class);
        ReflectionTestUtils.invokeMethod(new ClinicSeedRunner(), "seedSlotsFor", completeDoc, slotRepo, sgMock);
        verify(sgMock, Mockito.atLeastOnce()).ensureHorizon(docId, 30);
    }
}
