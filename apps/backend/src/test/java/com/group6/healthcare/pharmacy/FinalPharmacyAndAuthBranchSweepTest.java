package com.group6.healthcare.pharmacy;

import com.group6.healthcare.auth.controller.AuthController;
import com.group6.healthcare.auth.dto.LoginRequest;
import com.group6.healthcare.auth.entity.PasswordResetToken;
import com.group6.healthcare.auth.entity.RefreshToken;
import com.group6.healthcare.auth.repository.PasswordResetTokenRepository;
import com.group6.healthcare.auth.repository.RefreshTokenRepository;
import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.auth.service.AuthEmailService;
import com.group6.healthcare.auth.service.AuthRateLimitService;
import com.group6.healthcare.auth.service.AuthService;
import com.group6.healthcare.auth.service.JwtService;
import com.group6.healthcare.auth.service.PasswordResetService;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.MealTiming;
import com.group6.healthcare.clinic.entity.PharmacyOrder;
import com.group6.healthcare.clinic.entity.PharmacyOrderStatus;
import com.group6.healthcare.clinic.entity.Prescription;
import com.group6.healthcare.clinic.entity.PrescriptionItem;
import com.group6.healthcare.clinic.entity.PrescriptionStatus;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.PharmacyOrderRepository;
import com.group6.healthcare.clinic.repository.PrescriptionItemRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.service.PharmacyOrderService;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.pharmacy.dto.AddToCartRequest;
import com.group6.healthcare.pharmacy.dto.PharmacyCheckoutRequest;
import com.group6.healthcare.pharmacy.dto.UpdateCartItemRequest;
import com.group6.healthcare.pharmacy.dto.VerifyPharmacyPaymentRequest;
import com.group6.healthcare.pharmacy.entity.CommerceOrderStatus;
import com.group6.healthcare.pharmacy.entity.CommercePaymentStatus;
import com.group6.healthcare.pharmacy.entity.Medicine;
import com.group6.healthcare.pharmacy.entity.PharmacyCart;
import com.group6.healthcare.pharmacy.entity.PharmacyCartItem;
import com.group6.healthcare.pharmacy.entity.PharmacyCommerceOrder;
import com.group6.healthcare.pharmacy.entity.PharmacyCommerceOrderItem;
import com.group6.healthcare.pharmacy.repository.MedicineCategoryRepository;
import com.group6.healthcare.pharmacy.repository.MedicineRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCartItemRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCartRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCommerceOrderRepository;
import com.group6.healthcare.pharmacy.service.MedicineService;
import com.group6.healthcare.pharmacy.service.PharmacyCartService;
import com.group6.healthcare.pharmacy.service.PharmacyCommerceOrderService;
import com.group6.healthcare.pharmacy.service.PharmacyInvoicePdfService;
import com.group6.healthcare.user.controller.PatientProfileController;
import com.group6.healthcare.user.dto.UpdatePatientProfileRequest;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import jakarta.mail.internet.MimeMessage;
import org.junit.jupiter.api.Test;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.security.authentication.BadCredentialsException;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.util.ReflectionTestUtils;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.time.OffsetDateTime;
import java.util.ArrayList;
import java.util.HexFormat;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

class FinalPharmacyAndAuthBranchSweepTest {

    @Test
    void coversPharmacyServicesCartMedicineOrdersAndInvoicePdfBranches() {
        PharmacyCommerceOrderRepository orderRepo = mock(PharmacyCommerceOrderRepository.class);
        PharmacyCartRepository cartRepo = mock(PharmacyCartRepository.class);
        PharmacyCartItemRepository cartItemRepo = mock(PharmacyCartItemRepository.class);
        MedicineRepository medRepo = mock(MedicineRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        PharmacyInvoicePdfService pdfSvc = new PharmacyInvoicePdfService();

        PharmacyCommerceOrderService svc = new PharmacyCommerceOrderService(
                orderRepo, cartRepo, cartItemRepo, medRepo, userRepo, rxRepo, pdfSvc);
        ReflectionTestUtils.setField(svc, "razorpayKeyId", "rzp_live_x");
        ReflectionTestUtils.setField(svc, "razorpayKeySecret", "sec");
        ReflectionTestUtils.setField(svc, "activeProfile", "prod");

        UUID uid = UUID.randomUUID();
        when(userRepo.findById(uid)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class,
                () -> svc.createCheckoutOrder(uid, new PharmacyCheckoutRequest("N", "99", "S", "C", "ST", "1", null, "")));

        User u = User.builder().id(uid).fullName("Pat").build();
        when(userRepo.findById(uid)).thenReturn(Optional.of(u));
        when(cartRepo.findByUserId(uid)).thenReturn(Optional.empty());
        assertThrows(IllegalArgumentException.class,
                () -> svc.createCheckoutOrder(uid, new PharmacyCheckoutRequest("N", "99", "S", "C", "ST", "1", null, "")));

        // Prescription not found lambda + priced cart > FREE_DELIVERY_THRESHOLD_PAISE + discountedPricePaise < pricePaise
        Medicine expensiveRx = Medicine.builder().id(UUID.randomUUID()).name("DrugX")
                .pricePaise(60000L).discountedPricePaise(55000L).stockQuantity(5)
                .active(true).requiresPrescription(true).build();
        PharmacyCart cart = PharmacyCart.builder().id(UUID.randomUUID()).userId(uid).items(new ArrayList<>(List.of(
                PharmacyCartItem.builder().medicine(expensiveRx).quantity(1).build()))).build();
        when(cartRepo.findByUserId(uid)).thenReturn(Optional.of(cart));
        UUID missRx = UUID.randomUUID();
        when(rxRepo.findById(missRx)).thenReturn(Optional.empty());
        assertThrows(IllegalArgumentException.class,
                () -> svc.createCheckoutOrder(uid, new PharmacyCheckoutRequest("N", "99", "S", "C", "ST", "1", missRx, null)));

        // Non-discounted item with discountedPricePaise = 0 and notes = [FORCE_BUY]
        Medicine noDiscMed = Medicine.builder().id(UUID.randomUUID()).name("DrugY")
                .pricePaise(60000L).discountedPricePaise(0L).stockQuantity(5)
                .active(true).requiresPrescription(true).build();
        cart.setItems(new ArrayList<>(List.of(PharmacyCartItem.builder().medicine(noDiscMed).quantity(1).build())));
        when(orderRepo.save(any())).thenAnswer(inv -> {
            PharmacyCommerceOrder o = inv.getArgument(0);
            if (o.getId() == null) o.setId(UUID.randomUUID());
            return o;
        });
        assertEquals(60000L, svc.createCheckoutOrder(uid,
                new PharmacyCheckoutRequest("N", "99", "S", "C", "ST", "1", null, "[FORCE_BUY]")).amountPaise());

        // verifyPayment edge cases (null/blank, order_sim_, pay_sim_, activeProfile="dev", "test")
        assertThrows(IllegalArgumentException.class, () -> svc.verifyPayment(uid, null));
        assertThrows(IllegalArgumentException.class, () -> svc.verifyPayment(uid, new VerifyPharmacyPaymentRequest(null, "p", "s")));
        assertThrows(IllegalArgumentException.class, () -> svc.verifyPayment(uid, new VerifyPharmacyPaymentRequest(" ", "p", "s")));

        PharmacyCommerceOrder simOrder = PharmacyCommerceOrder.builder()
                .id(UUID.randomUUID()).orderNumber("PC-S1").userId(uid)
                .orderStatus(CommerceOrderStatus.PENDING_PAYMENT).paymentStatus(CommercePaymentStatus.PENDING)
                .razorpayOrderId("order_sim_1").items(List.of()).build();
        when(orderRepo.findByRazorpayOrderIdForUpdate("order_sim_1")).thenReturn(Optional.of(simOrder));
        assertEquals("SUCCESS", svc.verifyPayment(uid, new VerifyPharmacyPaymentRequest("order_sim_1", "pay_1", "sandbox_signature")).paymentStatus());

        PharmacyCommerceOrder devOrder = PharmacyCommerceOrder.builder()
                .id(UUID.randomUUID()).orderNumber("PC-S2").userId(uid)
                .orderStatus(CommerceOrderStatus.PENDING_PAYMENT).paymentStatus(CommercePaymentStatus.PENDING)
                .razorpayOrderId("order_real_2").items(List.of()).build();
        when(orderRepo.findByRazorpayOrderIdForUpdate("order_real_2")).thenReturn(Optional.of(devOrder));
        assertEquals("SUCCESS", svc.verifyPayment(uid, new VerifyPharmacyPaymentRequest("order_real_2", "pay_sim_2", "test_signature")).paymentStatus());

        ReflectionTestUtils.setField(svc, "activeProfile", "dev");
        devOrder.setPaymentStatus(CommercePaymentStatus.PENDING);
        assertEquals("SUCCESS", svc.verifyPayment(uid, new VerifyPharmacyPaymentRequest("order_real_2", "pay_2", "sandbox_signature")).paymentStatus());

        ReflectionTestUtils.setField(svc, "activeProfile", "test");
        devOrder.setPaymentStatus(CommercePaymentStatus.PENDING);
        assertEquals("SUCCESS", svc.verifyPayment(uid, new VerifyPharmacyPaymentRequest("order_real_2", "pay_2", "sandbox_signature")).paymentStatus());

        UUID missOrd = UUID.randomUUID();
        when(orderRepo.findById(missOrd)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> svc.getOrderDetails(uid, missOrd));
        assertThrows(ResourceNotFoundException.class, () -> svc.generateInvoicePdf(uid, missOrd));
        assertThrows(ResourceNotFoundException.class, () -> svc.generateInvoicePdfPublic(missOrd));

        // PharmacyInvoicePdfService null items & null unitPricePaise/quantity branches
        PharmacyCommerceOrder nullItemsOrd = PharmacyCommerceOrder.builder()
                .id(UUID.randomUUID()).orderNumber("PC-PDF1").userId(uid).orderStatus(CommerceOrderStatus.PLACED)
                .paymentStatus(CommercePaymentStatus.SUCCESS).items(null).build();
        assertTrue(pdfSvc.generateInvoicePdf(nullItemsOrd).length > 100);
        PharmacyCommerceOrder nullPriceOrd = PharmacyCommerceOrder.builder()
                .id(UUID.randomUUID()).orderNumber("PC-PDF2").userId(uid).orderStatus(CommerceOrderStatus.PLACED)
                .paymentStatus(CommercePaymentStatus.SUCCESS).items(List.of(
                        PharmacyCommerceOrderItem.builder().medicineName("M1").unitPricePaise(null).quantity(null).build(),
                        PharmacyCommerceOrderItem.builder().medicineName("M2").unitPricePaise(100L).quantity(2).build()
                )).build();
        assertTrue(pdfSvc.generateInvoicePdf(nullPriceOrd).length > 100);

        // PharmacyCartService branches
        PharmacyCartService cartSvc = new PharmacyCartService(cartRepo, cartItemRepo, medRepo, userRepo);
        when(userRepo.findById(missOrd)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> cartSvc.getCartResponse(missOrd));

        when(medRepo.findById(missOrd)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> cartSvc.addToCart(uid, new AddToCartRequest(missOrd, 1)));
        when(cartItemRepo.findById(missOrd)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> cartSvc.updateItemQuantity(uid, missOrd, new UpdateCartItemRequest(1)));
        assertThrows(ResourceNotFoundException.class, () -> cartSvc.removeItem(uid, missOrd));

        PharmacyCart nullItemsCart = PharmacyCart.builder().id(UUID.randomUUID()).userId(uid).items(null).build();
        assertEquals(0, cartSvc.buildCartResponse(nullItemsCart).items().size());
        PharmacyCart pricedCart = PharmacyCart.builder().id(UUID.randomUUID()).userId(uid).items(List.of(
                PharmacyCartItem.builder().medicine(Medicine.builder().id(UUID.randomUUID()).name("A")
                        .pricePaise(60000L).discountedPricePaise(null).stockQuantity(5).requiresPrescription(false).build()).quantity(1).build(),
                PharmacyCartItem.builder().medicine(Medicine.builder().id(UUID.randomUUID()).name("B")
                        .pricePaise(500L).discountedPricePaise(600L).stockQuantity(5).requiresPrescription(false).build()).quantity(1).build()
        )).build();
        assertEquals(0L, cartSvc.buildCartResponse(pricedCart).deliveryFeePaise());

        // MedicineService blank vs non-blank search
        MedicineCategoryRepository catRepo = mock(MedicineCategoryRepository.class);
        MedicineService medSvc = new MedicineService(medRepo, catRepo);
        when(medRepo.searchMedicines(any(), any(), any(), any())).thenReturn(Page.empty());
        assertNotNull(medSvc.searchMedicines(null, "  ", null, PageRequest.of(0, 10)));
        assertNotNull(medSvc.searchMedicines(null, null, null, PageRequest.of(0, 10)));

        // Clinic PharmacyOrderService branches
        PharmacyOrderRepository clinicPoRepo = mock(PharmacyOrderRepository.class);
        PrescriptionItemRepository rxItemRepo = mock(PrescriptionItemRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        PharmacyOrderService clinicOrderSvc = new PharmacyOrderService(clinicPoRepo, rxRepo, rxItemRepo, docRepo, userRepo);
        UUID pharmId = UUID.randomUUID();
        UUID clinicOrdId = UUID.randomUUID();
        UUID clinicRxId = UUID.randomUUID();
        PharmacyOrder existingPharmOrd = PharmacyOrder.builder().id(clinicOrdId).prescriptionId(clinicRxId)
                .patientId(uid).pharmacistId(pharmId).status(PharmacyOrderStatus.NEW).build();
        when(clinicPoRepo.findById(clinicOrdId)).thenReturn(Optional.of(existingPharmOrd));
        when(rxRepo.findById(clinicRxId)).thenReturn(Optional.of(Prescription.builder().id(clinicRxId).doctorId(UUID.randomUUID()).build()));
        PrescriptionItem nullTimingsItem = mock(PrescriptionItem.class);
        when(nullTimingsItem.getMealTimingList()).thenReturn(null);
        when(nullTimingsItem.getDrugName()).thenReturn("Med");
        when(rxItemRepo.findByPrescriptionIdOrderByPositionAsc(clinicRxId)).thenReturn(List.of(nullTimingsItem));
        assertNotNull(clinicOrderSvc.cancelByPharmacist(pharmId, clinicOrdId, "  "));
        existingPharmOrd.setStatus(PharmacyOrderStatus.NEW);
        assertEquals("oos", clinicOrderSvc.cancelByPharmacist(pharmId, clinicOrdId, " oos ").cancelledReason());
        assertEquals("Med", PrescriptionItem.builder().drugName("Med").build().getDrugName());
        PrescriptionItem withTiming = new PrescriptionItem();
        withTiming.setMealTimingList(List.of(MealTiming.AFTER_LUNCH));
        assertEquals(List.of(MealTiming.AFTER_LUNCH), withTiming.getMealTimingList());
    }

    @Test
    void coversAuthServiceEmailPasswordResetAuthControllerAndPatientProfileControllerBranches() throws Exception {
        UserRepository userRepo = mock(UserRepository.class);
        RefreshTokenRepository rtRepo = mock(RefreshTokenRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        PasswordEncoder encoder = mock(PasswordEncoder.class);
        JwtService jwt = mock(JwtService.class);
        AuthRateLimitService limiter = mock(AuthRateLimitService.class);

        AuthService authSvc = new AuthService(userRepo, rtRepo, docRepo, encoder, jwt, limiter);
        assertThrows(BadCredentialsException.class, () -> authSvc.login(new LoginRequest("u@e.com", "pw")));
        assertThrows(BadCredentialsException.class, () -> authSvc.refresh("missing-tok"));

        UUID uid = UUID.randomUUID();
        byte[] digest = MessageDigest.getInstance("SHA-256").digest("valid-tok".getBytes(StandardCharsets.UTF_8));
        String hash = HexFormat.of().formatHex(digest);
        when(rtRepo.findByTokenHash(hash)).thenReturn(Optional.of(RefreshToken.builder()
                .userId(uid).tokenHash(hash).expiresAt(OffsetDateTime.now().plusDays(1)).revoked(false).build()));
        when(userRepo.findById(uid)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> authSvc.refresh("valid-tok"));

        assertTrue((Boolean) ReflectionTestUtils.invokeMethod(authSvc, "isBlank", (String) null));
        assertTrue((Boolean) ReflectionTestUtils.invokeMethod(authSvc, "isBlank", "   "));

        // AuthEmailService branches (sender fallback, null fullName, exception in setFrom(sender, personal))
        JavaMailSender mailSender = mock(JavaMailSender.class);
        MimeMessage mimeMsg = mock(MimeMessage.class);
        when(mailSender.createMimeMessage()).thenReturn(mimeMsg);
        AuthEmailService authEmail = new AuthEmailService();
        ReflectionTestUtils.setField(authEmail, "mailSender", mailSender);
        ReflectionTestUtils.setField(authEmail, "mailUsername", "user@smtp.com");
        ReflectionTestUtils.setField(authEmail, "mailFrom", "custom@pulsecare.app");
        ReflectionTestUtils.setField(authEmail, "appBaseUrl", "http://localhost:5173/");
        ReflectionTestUtils.setField(authEmail, "productName", "");
        authEmail.sendPasswordResetEmail(User.builder().id(uid).email("u@e.com").fullName(null).build(), "raw", 15);
        ReflectionTestUtils.setField(authEmail, "mailFrom", "no-reply@pulsecare.app");
        authEmail.sendPasswordResetEmail(User.builder().id(uid).email("u@e.com").fullName("Pat").build(), "raw", 15);
        ReflectionTestUtils.setField(authEmail, "mailFrom", " ");
        authEmail.sendPasswordResetEmail(User.builder().id(uid).email("u@e.com").fullName("Pat").build(), "raw", 15);

        // PasswordResetService disabled/deleted user branch on confirmReset
        PasswordResetTokenRepository prRepo = mock(PasswordResetTokenRepository.class);
        PasswordResetService prSvc = new PasswordResetService(userRepo, prRepo, rtRepo, encoder, authEmail);
        byte[] prDigest = MessageDigest.getInstance("SHA-256").digest("reset1".getBytes(StandardCharsets.UTF_8));
        String prHash = HexFormat.of().formatHex(prDigest);
        when(prRepo.findByTokenHash(prHash)).thenReturn(Optional.of(PasswordResetToken.builder()
                .userId(uid).tokenHash(prHash).expiresAt(OffsetDateTime.now().plusMinutes(10)).build()));
        when(userRepo.findById(uid)).thenReturn(Optional.of(User.builder().id(uid).enabled(true).isDeleted(true).build()));
        assertThrows(BusinessRuleException.class, () -> prSvc.confirmReset("reset1", "NewPass@123"));

        // AuthController & PatientProfileController orElseThrow lambdas and nullIfBlank branches
        AuthController authCtrl = new AuthController(authSvc, prSvc, limiter, userRepo);
        AppUserPrincipal princ = new AppUserPrincipal(uid, "u@e.com", "pw", Role.PATIENT.name(), true);
        when(userRepo.findById(uid)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> authCtrl.me(princ));

        PatientProfileController profCtrl = new PatientProfileController(userRepo);
        UpdatePatientProfileRequest blankUpd = new UpdatePatientProfileRequest(
                "Name", " ", null, " ", " ", " ", " ", " ", " ", " ", " ", " ", " ");
        assertThrows(ResourceNotFoundException.class, () -> profCtrl.update(princ, blankUpd));
        User u = User.builder().id(uid).email("u@e.com").fullName("Name").build();
        when(userRepo.findById(uid)).thenReturn(Optional.of(u));
        when(userRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        UpdatePatientProfileRequest nullFields = new UpdatePatientProfileRequest(
                null, null, null, null, null, null, null, null, null, null, null, null, null);
        assertNull(profCtrl.update(princ, nullFields).data().phone());
        assertNull(profCtrl.update(princ, blankUpd).data().bloodGroup());
    }
}
