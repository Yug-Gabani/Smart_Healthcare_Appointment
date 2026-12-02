package com.group6.healthcare.clinic.seed;

import com.cloudinary.Cloudinary;
import com.cloudinary.Uploader;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorScheduleTemplate;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.Hospital;
import com.group6.healthcare.clinic.entity.TriageAttachment;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.HospitalRepository;
import com.group6.healthcare.clinic.repository.TriageAttachmentRepository;
import com.group6.healthcare.clinic.service.FileStorageService;
import com.group6.healthcare.clinic.service.SlotGeneratorService;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.service.MinioStorageService;
import com.group6.healthcare.payment.service.WhatsAppNotificationService;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import org.springframework.boot.DefaultApplicationArguments;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.util.ReflectionTestUtils;

import java.io.IOException;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Instant;
import java.time.LocalDate;
import java.time.LocalTime;
import java.time.OffsetDateTime;
import java.time.ZoneId;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyMap;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class ClinicSeedAndStorageExtendedTest {

    @Test
    void adminAndPharmacistSeedersCoverCreateAndSkip() throws Exception {
        UserRepository userRepo = mock(UserRepository.class);
        PasswordEncoder encoder = mock(PasswordEncoder.class);
        when(encoder.encode(any())).thenReturn("encoded");

        AdminSeedRunner adminSeeder = new AdminSeedRunner();
        PharmacistSeedRunner pharmSeeder = new PharmacistSeedRunner();

        when(userRepo.existsByEmailIgnoreCase(AdminSeedRunner.ADMIN_EMAIL)).thenReturn(false).thenReturn(true);
        adminSeeder.seedAdmin(userRepo, encoder).run(new DefaultApplicationArguments());
        adminSeeder.seedAdmin(userRepo, encoder).run(new DefaultApplicationArguments());

        when(userRepo.existsByEmailIgnoreCase(PharmacistSeedRunner.PHARMACIST_EMAIL)).thenReturn(false).thenReturn(true);
        pharmSeeder.seedPharmacist(userRepo, encoder).run(new DefaultApplicationArguments());
        pharmSeeder.seedPharmacist(userRepo, encoder).run(new DefaultApplicationArguments());

        verify(userRepo, org.mockito.Mockito.times(2)).save(any(User.class));
    }

    @Test
    void hospitalCsvLoaderCoversSkipAndBatchLoad() throws Exception {
        HospitalRepository repo = mock(HospitalRepository.class);
        HospitalCsvLoader loader = new HospitalCsvLoader();

        when(repo.count()).thenReturn(10L);
        loader.hospitalCsvRunner(repo).run(new DefaultApplicationArguments());

        when(repo.count()).thenReturn(0L);
        when(repo.saveAll(any())).thenAnswer(inv -> inv.getArgument(0));
        loader.load(repo);
        verify(repo, org.mockito.Mockito.atLeastOnce()).saveAll(any());
    }

    @Test
    void clinicSeedRunnerCoversCleanupInsertBackfillAndSlotWindow() throws Exception {
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        DoctorScheduleTemplateRepository tplRepo = mock(DoctorScheduleTemplateRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        HospitalRepository hospRepo = mock(HospitalRepository.class);
        PasswordEncoder encoder = mock(PasswordEncoder.class);

        when(encoder.encode(any())).thenReturn("enc");
        when(hospRepo.findFirstByNameIgnoreCase(any())).thenReturn(Optional.empty());
        when(hospRepo.save(any(Hospital.class))).thenAnswer(inv -> {
            Hospital h = inv.getArgument(0);
            if (h.getId() == null) h.setId(UUID.randomUUID());
            return h;
        });
        when(userRepo.findByEmailIgnoreCase(any())).thenReturn(Optional.empty());
        when(userRepo.save(any(User.class))).thenAnswer(inv -> {
            User u = inv.getArgument(0);
            if (u.getId() == null) u.setId(UUID.randomUUID());
            return u;
        });

        UUID sarahId = UUID.randomUUID();
        Doctor sarahDirty = Doctor.builder()
                .id(sarahId).fullName("Dr. Sarah Mitchell, MD")
                .hospital("Old Hospital Name").specialty("EM").build();
        Doctor leakedOk = Doctor.builder().id(UUID.randomUUID()).fullName("Dr. Test Suite").build();

        when(docRepo.findAll()).thenReturn(List.of(leakedOk, sarahDirty));
        doThrow(new RuntimeException("FK constraint")).when(docRepo).delete(leakedOk);
        when(docRepo.save(any(Doctor.class))).thenAnswer(inv -> {
            Doctor d = inv.getArgument(0);
            if (d.getId() == null) d.setId(UUID.randomUUID());
            return d;
        });

        DoctorScheduleTemplate existingTpl = DoctorScheduleTemplate.builder().doctorId(sarahId).dayOfWeek(1).build();
        when(tplRepo.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(any()))
                .thenReturn(List.of(existingTpl))
                .thenReturn(List.of());

        OffsetDateTime existingSlotAt = LocalDate.now().plusDays(1)
                .atTime(LocalTime.of(9, 30)).atZone(ZoneId.systemDefault()).toOffsetDateTime();
        DoctorSlot existingSlot = DoctorSlot.builder().doctorId(sarahId).slotAt(existingSlotAt).build();
        List<DoctorSlot> plenty = java.util.Collections.nCopies(95, existingSlot);
        when(slotRepo.findOpenSlots(any(), any()))
                .thenReturn(List.of(existingSlot))
                .thenReturn(plenty);
        when(slotRepo.save(any())).thenThrow(new RuntimeException("dup")).thenAnswer(inv -> inv.getArgument(0));

        SlotGeneratorService slotGen = mock(SlotGeneratorService.class);
        ClinicSeedRunner runner = new ClinicSeedRunner();
        runner.clinicSeed(docRepo, slotRepo, tplRepo, slotGen, userRepo, hospRepo, encoder)
                .run(new DefaultApplicationArguments());

        assertThat(sarahDirty.getUserId()).isNotNull();
        assertThat(sarahDirty.getHospitalId()).isNotNull();
        assertThat(sarahDirty.getReviewCount()).isEqualTo(18);
    }

    @Test
    @SuppressWarnings("unchecked")
    void fileStorageServiceCoversCloudinaryAndErrorBranches(@TempDir Path tempDir) throws Exception {
        TriageAttachmentRepository repo = mock(TriageAttachmentRepository.class);
        Cloudinary cloudinary = mock(Cloudinary.class);
        Uploader uploader = mock(Uploader.class);
        when(cloudinary.uploader()).thenReturn(uploader);

        // Non-writable path fallback when Cloudinary IS present
        Path blockedFile = tempDir.resolve("file-not-dir");
        Files.writeString(blockedFile, "x");
        FileStorageService svc = new FileStorageService(blockedFile.toString(), "pulsecare", repo, Optional.of(cloudinary));

        // Cloudinary missing -> fails constructor on non-writable dir
        assertThatThrownBy(() -> new FileStorageService(blockedFile.toString(), "pulsecare", repo, Optional.empty()))
                .isInstanceOf(RuntimeException.class);

        when(repo.save(any())).thenAnswer(inv -> {
            TriageAttachment a = inv.getArgument(0);
            if (a.getId() == null) a.setId(UUID.randomUUID());
            return a;
        });

        // Empty file throws
        MockMultipartFile emptyFile = new MockMultipartFile("file", "", null, new byte[0]);
        assertThatThrownBy(() -> svc.storeFile(UUID.randomUUID(), emptyFile, null, null, null))
                .isInstanceOf(IllegalArgumentException.class);

        // Blank filename, null content-type, Cloudinary upload success
        MockMultipartFile validFile = new MockMultipartFile("file", "   ", null, "data".getBytes());
        when(uploader.upload(any(), anyMap())).thenReturn(Map.of("secure_url", "https://cdn.example/1.bin"));
        var res = svc.storeFile(UUID.randomUUID(), validFile, "", null, null);
        assertThat(res.fileUrl()).isEqualTo("https://cdn.example/1.bin");

        // Missing secure_url throws RuntimeException
        when(uploader.upload(any(), anyMap())).thenReturn(Map.of());
        assertThatThrownBy(() -> svc.storeFile(UUID.randomUUID(), validFile, "LAB", null, null))
                .isInstanceOf(RuntimeException.class);

        // IOException during Cloudinary upload throws RuntimeException
        when(uploader.upload(any(), anyMap())).thenThrow(new IOException("upload err"));
        assertThatThrownBy(() -> svc.storeFile(UUID.randomUUID(), validFile, "LAB", null, null))
                .isInstanceOf(RuntimeException.class);

        // Path traversal / nonexistent local resource
        FileStorageService localSvc = new FileStorageService(tempDir.toString(), "pulsecare", repo, Optional.empty());
        assertThatThrownBy(() -> localSvc.loadAsResource("../secret.txt"))
                .isInstanceOf(IllegalArgumentException.class);
        assertThatThrownBy(() -> localSvc.loadAsResource("missing.txt"))
                .isInstanceOf(com.group6.healthcare.common.exception.ResourceNotFoundException.class);

        // Assessments + linkAttachments + deleteAttachment (unauthorized + admin on Cloudinary + local)
        UUID patId = UUID.randomUUID();
        UUID attId = UUID.randomUUID();
        TriageAttachment att = TriageAttachment.builder().id(attId).patientId(patId).storedFileName("a.txt").build();
        when(repo.findByAssessmentId(any())).thenReturn(List.of(att));
        assertThat(localSvc.getAttachmentsForAssessment(UUID.randomUUID())).hasSize(1);
        localSvc.linkAttachmentsToAppointment(null, UUID.randomUUID());
        localSvc.linkAttachmentsToAppointment(List.of(), UUID.randomUUID());
        when(repo.findByIdIn(any())).thenReturn(List.of(att));
        localSvc.linkAttachmentsToAppointment(List.of(attId), UUID.randomUUID());
        when(repo.findById(attId)).thenReturn(Optional.of(att));
        assertThatThrownBy(() -> svc.deleteAttachment(UUID.randomUUID(), attId, false))
                .isInstanceOf(AccessDeniedException.class);
        svc.deleteAttachment(UUID.randomUUID(), attId, true);
    }

    @Test
    @SuppressWarnings("unchecked")
    void minioAndWhatsAppServicesCoverHttpPaths() throws Exception {
        // MinIO tests
        MinioStorageService minio = new MinioStorageService();
        assertThat(minio.getStoredUrl("ord1")).contains("ord1");
        assertThat(minio.uploadReceiptPdf("ord1", null)).contains("ord1");

        HttpClient minioClient = mock(HttpClient.class);
        HttpResponse<Object> r404 = mock(HttpResponse.class);
        when(r404.statusCode()).thenReturn(404);
        HttpResponse<Object> r200 = mock(HttpResponse.class);
        when(r200.statusCode()).thenReturn(200);
        HttpResponse<Object> r500 = mock(HttpResponse.class);
        when(r500.statusCode()).thenReturn(500);
        when(r500.body()).thenReturn("err");

        ReflectionTestUtils.setField(minio, "enabled", true);
        ReflectionTestUtils.setField(minio, "httpClient", minioClient);
        when(minioClient.send(any(HttpRequest.class), any()))
                .thenReturn(r404, r200, r200)
                .thenReturn(r200, r500)
                .thenThrow(new IOException("offline"));

        assertThat(minio.uploadReceiptPdf("ord1", "pdf".getBytes())).startsWith("http://localhost:9000/pulsecare-invoices/");
        assertThat(minio.getStoredUrl("ord1")).startsWith("http://localhost:9000");
        assertThat(minio.uploadReceiptPdf("ord2", "pdf".getBytes())).isEqualTo("/api/v1/payments/receipt/ord2/pdf");
        assertThat(minio.uploadReceiptPdf("ord3", "pdf".getBytes())).isEqualTo("/api/v1/payments/receipt/ord3/pdf");

        // WhatsApp tests (Meta + Twilio + fallbacks + firewall + 24hr template + normalizePhoneNumber)
        WhatsAppNotificationService wa = new WhatsAppNotificationService();
        HttpClient waClient = mock(HttpClient.class);
        ReflectionTestUtils.setField(wa, "httpClient", waClient);
        ReflectionTestUtils.setField(wa, "whatsappEnabled", true);
        ReflectionTestUtils.setField(wa, "metaAccessToken", "tok");
        ReflectionTestUtils.setField(wa, "metaPhoneNumberId", "123");
        ReflectionTestUtils.setField(wa, "twilioAccountSid", "sid");
        ReflectionTestUtils.setField(wa, "twilioAuthToken", "tauth");
        ReflectionTestUtils.setField(wa, "twilioFromNumber", "+14155550100");
        ReflectionTestUtils.setField(wa, "twilioContentSid", "HX123");

        PaymentSuccessEvent evt = new PaymentSuccessEvent(
                UUID.randomUUID(), "u@e.com", "Pat", "Dr. A",
                50000L, "INR", "pay1", "ord1", Instant.now(), null, "");

        HttpResponse<Object> okResp = mock(HttpResponse.class);
        when(okResp.statusCode()).thenReturn(200);
        when(okResp.body()).thenReturn("{\"ok\":true}");
        HttpResponse<Object> fwResp = mock(HttpResponse.class);
        when(fwResp.statusCode()).thenReturn(403);
        when(fwResp.body()).thenReturn("blocked socialweb category");
        HttpResponse<Object> winResp = mock(HttpResponse.class);
        when(winResp.statusCode()).thenReturn(400);
        when(winResp.body()).thenReturn("error 131047 outside 24 hours");
        HttpResponse<Object> badResp = mock(HttpResponse.class);
        when(badResp.statusCode()).thenReturn(400);
        when(badResp.body()).thenReturn("bad request");

        // provider=meta: 200 ok
        ReflectionTestUtils.setField(wa, "provider", "meta");
        when(waClient.send(any(HttpRequest.class), any())).thenReturn(okResp);
        assertThat(wa.sendPaymentReceipt(evt)).isTrue();

        // provider=meta: 403 firewall -> falls back to twilio 200
        when(waClient.send(any(HttpRequest.class), any())).thenReturn(fwResp, okResp);
        assertThat(wa.sendPaymentReceipt(evt)).isTrue();

        // provider=meta: 24h template retry -> ok
        when(waClient.send(any(HttpRequest.class), any())).thenReturn(winResp, okResp);
        assertThat(wa.sendPaymentReceipt(evt)).isTrue();

        // provider=meta: generic failure + twilio failure -> false
        when(waClient.send(any(HttpRequest.class), any())).thenReturn(badResp, badResp);
        assertThat(wa.sendPaymentReceipt(evt)).isFalse();

        // provider=twilio: fail -> falls back to meta exception
        ReflectionTestUtils.setField(wa, "provider", "twilio");
        when(waClient.send(any(HttpRequest.class), any())).thenThrow(new IOException("tw err")).thenThrow(new IOException("meta err"));
        assertThat(wa.sendPaymentReceipt(evt)).isFalse();

        // provider=other + meta present
        ReflectionTestUtils.setField(wa, "provider", "custom");
        when(waClient.send(any(HttpRequest.class), any())).thenReturn(okResp);
        assertThat(wa.sendPaymentReceipt(evt)).isTrue();

        // twilio only missing credentials + normalize variants
        ReflectionTestUtils.setField(wa, "metaAccessToken", "");
        ReflectionTestUtils.setField(wa, "twilioFromNumber", "whatsapp:+1415");
        assertThat(wa.sendPaymentReceipt(evt)).isTrue();
        ReflectionTestUtils.setField(wa, "twilioAccountSid", "");
        assertThat(wa.sendPaymentReceipt(evt)).isFalse();
        assertThat(wa.normalizePhoneNumber("9876543210")).isEqualTo("+919876543210");
        assertThat(wa.normalizePhoneNumber("919876543210")).isEqualTo("+919876543210");
        assertThat(wa.normalizePhoneNumber("+14155550100")).isEqualTo("+14155550100");
    }
}

