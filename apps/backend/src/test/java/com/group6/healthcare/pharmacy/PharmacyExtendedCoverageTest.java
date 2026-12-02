package com.group6.healthcare.pharmacy;

import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.common.dto.ApiResponse;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.pharmacy.controller.MedicineCatalogController;
import com.group6.healthcare.pharmacy.controller.PharmacyCartController;
import com.group6.healthcare.pharmacy.controller.PharmacyCheckoutController;
import com.group6.healthcare.pharmacy.controller.PharmacyUserOrdersController;
import com.group6.healthcare.pharmacy.dto.AddToCartRequest;
import com.group6.healthcare.pharmacy.dto.CartResponse;
import com.group6.healthcare.pharmacy.dto.CommerceOrderResponse;
import com.group6.healthcare.pharmacy.dto.MedicineCategoryResponse;
import com.group6.healthcare.pharmacy.dto.MedicineResponse;
import com.group6.healthcare.pharmacy.dto.PharmacyCheckoutRequest;
import com.group6.healthcare.pharmacy.dto.PharmacyCheckoutResponse;
import com.group6.healthcare.pharmacy.dto.UpdateCartItemRequest;
import com.group6.healthcare.pharmacy.dto.VerifyPharmacyPaymentRequest;
import com.group6.healthcare.pharmacy.entity.CommerceOrderStatus;
import com.group6.healthcare.pharmacy.entity.CommercePaymentStatus;
import com.group6.healthcare.pharmacy.entity.Medicine;
import com.group6.healthcare.pharmacy.entity.MedicineCategory;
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
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.Test;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.PageRequest;
import org.springframework.http.ResponseEntity;
import org.springframework.test.util.ReflectionTestUtils;

import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.HexFormat;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class PharmacyExtendedCoverageTest {

    @Test
    void pharmacyControllersDelegateCorrectly() {
        UUID uid = UUID.randomUUID();
        UUID orderId = UUID.randomUUID();
        UUID itemId = UUID.randomUUID();
        UUID medId = UUID.randomUUID();
        AppUserPrincipal principal = new AppUserPrincipal(uid, "p@example.com", "h", "PATIENT", true);

        PharmacyCommerceOrderService orderSvc = mock(PharmacyCommerceOrderService.class);
        CommerceOrderResponse sampleOrder = new CommerceOrderResponse(
                orderId, "ORD-1", uid, List.of(), 5000L, 0L, 5000L, 10000L,
                "PLACED", "SUCCESS", "order_1", "pay_1",
                "Pat", "999", "St", "City", "ST", "123456", null, null, null, null);
        when(orderSvc.getUserOrders(uid)).thenReturn(List.of(sampleOrder));
        when(orderSvc.getOrderDetails(uid, orderId)).thenReturn(sampleOrder);
        when(orderSvc.generateInvoicePdf(uid, orderId)).thenReturn(new byte[] {1, 2, 3});

        PharmacyUserOrdersController ordersCtrl = new PharmacyUserOrdersController(orderSvc);
        assertThat(ordersCtrl.listOrders(principal).data()).hasSize(1);
        assertThat(ordersCtrl.getOrder(principal, orderId).data().orderNumber()).isEqualTo("ORD-1");
        ResponseEntity<byte[]> pdfResp = ordersCtrl.downloadInvoicePdf(principal, orderId);
        assertThat(pdfResp.getStatusCode().value()).isEqualTo(200);
        assertThat(pdfResp.getBody()).containsExactly(1, 2, 3);

        PharmacyCheckoutResponse checkoutResp = new PharmacyCheckoutResponse(
                orderId, "ORD-1", "order_1", 10000L, "INR", "rzp_test", "PENDING_PAYMENT", "PENDING");
        when(orderSvc.createCheckoutOrder(any(), any())).thenReturn(checkoutResp);
        when(orderSvc.verifyPayment(any(), any())).thenReturn(sampleOrder);

        PharmacyCheckoutController checkoutCtrl = new PharmacyCheckoutController(orderSvc);
        assertThat(checkoutCtrl.createOrder(principal, new PharmacyCheckoutRequest(
                "Pat", "999", "St", "City", "ST", "123456", null, null)).getStatusCode().value()).isEqualTo(201);
        assertThat(checkoutCtrl.verifyPayment(principal, new VerifyPharmacyPaymentRequest(
                "order_1", "pay_1", "sig")).getStatusCode().value()).isEqualTo(200);

        MedicineService medSvc = mock(MedicineService.class);
        MedicineCategoryResponse catResp = new MedicineCategoryResponse(UUID.randomUUID(), "Pain", "pain", "desc", "pill", true);
        MedicineResponse medResp = new MedicineResponse(medId, catResp.id(), "Pain", "Paracetamol", "Acme",
                "desc", "500mg", "1 tab", "after food", 5000L, 4500L, 10, null, false, true, null);
        when(medSvc.listCategories()).thenReturn(List.of(catResp));
        when(medSvc.searchMedicines(any(), any(), any(), any())).thenReturn(new PageImpl<>(List.of(medResp)));
        when(medSvc.getFeaturedMedicines()).thenReturn(List.of(medResp));
        when(medSvc.getMedicineById(medId)).thenReturn(medResp);

        MedicineCatalogController catCtrl = new MedicineCatalogController(medSvc);
        assertThat(catCtrl.listCategories().data()).hasSize(1);
        assertThat(catCtrl.searchMedicines(null, "para", false, 0, 10, "name", "DESC").data().getContent()).hasSize(1);
        assertThat(catCtrl.searchMedicines(null, null, null, 0, 10, "name", "ASC").data().getContent()).hasSize(1);
        assertThat(catCtrl.getFeaturedMedicines().data()).hasSize(1);
        assertThat(catCtrl.getMedicineById(medId).data().name()).isEqualTo("Paracetamol");

        PharmacyCartService cartSvc = mock(PharmacyCartService.class);
        CartResponse sampleCart = new CartResponse(UUID.randomUUID(), List.of(), 0, 0L, 0L, 0L, 0L, false);
        when(cartSvc.getCartResponse(uid)).thenReturn(sampleCart);
        when(cartSvc.addToCart(any(), any())).thenReturn(sampleCart);
        when(cartSvc.updateItemQuantity(any(), any(), any())).thenReturn(sampleCart);
        when(cartSvc.removeItem(any(), any())).thenReturn(sampleCart);
        when(cartSvc.clearCart(uid)).thenReturn(sampleCart);

        PharmacyCartController cartCtrl = new PharmacyCartController(cartSvc);
        assertThat(cartCtrl.getCart(principal).data()).isEqualTo(sampleCart);
        assertThat(cartCtrl.addToCart(principal, new AddToCartRequest(medId, 2)).getStatusCode().value()).isEqualTo(201);
        assertThat(cartCtrl.updateItemQuantity(principal, itemId, new UpdateCartItemRequest(3)).data()).isEqualTo(sampleCart);
        assertThat(cartCtrl.removeItem(principal, itemId).data()).isEqualTo(sampleCart);
        assertThat(cartCtrl.clearCart(principal).data()).isEqualTo(sampleCart);
    }

    @Test
    void medicineServiceAndCartServiceCoverAllBranches() {
        UUID uid = UUID.randomUUID();
        UUID otherCartId = UUID.randomUUID();
        UUID cartId = UUID.randomUUID();
        UUID medId = UUID.randomUUID();
        UUID itemId = UUID.randomUUID();

        MedicineRepository medRepo = mock(MedicineRepository.class);
        MedicineCategoryRepository catRepo = mock(MedicineCategoryRepository.class);
        MedicineService medSvc = new MedicineService(medRepo, catRepo);

        MedicineCategory cat = new MedicineCategory();
        cat.setId(UUID.randomUUID());
        cat.setName("General");
        cat.setActive(true);
        Medicine med = Medicine.builder().id(medId).category(cat).name("Ibuprofen").manufacturer("Acme")
                .pricePaise(10000L).discountedPricePaise(8000L).stockQuantity(5).active(true).build();
        when(medRepo.findTop8ByActiveTrueOrderByCreatedAtDesc()).thenReturn(List.of(med));
        when(medRepo.findById(medId)).thenReturn(Optional.of(med));
        when(medRepo.searchMedicines(null, "ibu", null, PageRequest.of(0, 10))).thenReturn(new PageImpl<>(List.of(med)));
        assertThat(medSvc.getFeaturedMedicines()).hasSize(1);
        assertThat(medSvc.getMedicineById(medId).name()).isEqualTo("Ibuprofen");
        assertThat(medSvc.searchMedicines(null, "  ibu ", null, PageRequest.of(0, 10)).getTotalElements()).isEqualTo(1);
        assertThatThrownBy(() -> medSvc.getMedicineById(UUID.randomUUID())).isInstanceOf(ResourceNotFoundException.class);

        PharmacyCartRepository cartRepo = mock(PharmacyCartRepository.class);
        PharmacyCartItemRepository cartItemRepo = mock(PharmacyCartItemRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        PharmacyCartService cartSvc = new PharmacyCartService(cartRepo, cartItemRepo, medRepo, userRepo);

        PharmacyCart cart = PharmacyCart.builder().id(cartId).userId(uid).items(new ArrayList<>()).build();
        when(cartRepo.findByUserId(uid)).thenReturn(Optional.of(cart));
        when(cartRepo.findById(cartId)).thenReturn(Optional.of(cart));

        med.setActive(false);
        assertThatThrownBy(() -> cartSvc.addToCart(uid, new AddToCartRequest(medId, 1)))
                .isInstanceOf(IllegalArgumentException.class);

        med.setActive(true);
        PharmacyCartItem existing = PharmacyCartItem.builder().id(itemId).cart(cart).medicine(med).quantity(2).build();
        cart.getItems().add(existing);
        when(cartItemRepo.findByCartIdAndMedicineId(cartId, medId)).thenReturn(Optional.of(existing));
        CartResponse incremented = cartSvc.addToCart(uid, new AddToCartRequest(medId, 1));
        assertThat(incremented.totalItemsCount()).isEqualTo(3);

        PharmacyCart wrongCart = PharmacyCart.builder().id(otherCartId).userId(UUID.randomUUID()).build();
        PharmacyCartItem wrongItem = PharmacyCartItem.builder().id(itemId).cart(wrongCart).medicine(med).quantity(1).build();
        when(cartItemRepo.findById(itemId)).thenReturn(Optional.of(wrongItem));
        assertThatThrownBy(() -> cartSvc.updateItemQuantity(uid, itemId, new UpdateCartItemRequest(2)))
                .isInstanceOf(IllegalArgumentException.class);
        assertThatThrownBy(() -> cartSvc.removeItem(uid, itemId))
                .isInstanceOf(IllegalArgumentException.class);

        when(cartItemRepo.findById(itemId)).thenReturn(Optional.of(existing));
        assertThatThrownBy(() -> cartSvc.updateItemQuantity(uid, itemId, new UpdateCartItemRequest(10)))
                .isInstanceOf(IllegalArgumentException.class);
        CartResponse removedZero = cartSvc.updateItemQuantity(uid, itemId, new UpdateCartItemRequest(0));
        assertThat(removedZero.totalItemsCount()).isEqualTo(0);

        cart.getItems().add(existing);
        assertThat(cartSvc.clearCart(uid).totalItemsCount()).isEqualTo(0);
    }

    @Test
    void commerceOrderServiceCoversVerificationFailureHmacAndPdf() throws Exception {
        UUID uid = UUID.randomUUID();
        UUID otherUid = UUID.randomUUID();
        UUID orderUuid = UUID.randomUUID();
        UUID medId = UUID.randomUUID();

        PharmacyCommerceOrderRepository orderRepo = mock(PharmacyCommerceOrderRepository.class);
        PharmacyCartRepository cartRepo = mock(PharmacyCartRepository.class);
        PharmacyCartItemRepository cartItemRepo = mock(PharmacyCartItemRepository.class);
        MedicineRepository medRepo = mock(MedicineRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        PharmacyInvoicePdfService pdfSvc = mock(PharmacyInvoicePdfService.class);
        UserNotificationService notifSvc = mock(UserNotificationService.class);

        PharmacyCommerceOrderService svc = new PharmacyCommerceOrderService(
                orderRepo, cartRepo, cartItemRepo, medRepo, userRepo, rxRepo, pdfSvc);
        ReflectionTestUtils.setField(svc, "razorpayKeyId", "rzp_live_key");
        ReflectionTestUtils.setField(svc, "razorpayKeySecret", "super_secret_123");
        ReflectionTestUtils.setField(svc, "activeProfile", "prod");
        ReflectionTestUtils.setField(svc, "notificationService", notifSvc);

        User user = User.builder().id(uid).email("p@example.com").fullName("Pat").role(Role.PATIENT).enabled(true).build();
        when(userRepo.findById(uid)).thenReturn(Optional.of(user));
        PharmacyCart emptyCart = PharmacyCart.builder().id(UUID.randomUUID()).userId(uid).items(new ArrayList<>()).build();
        when(cartRepo.findByUserId(uid)).thenReturn(Optional.of(emptyCart));
        assertThatThrownBy(() -> svc.createCheckoutOrder(uid, new PharmacyCheckoutRequest(
                "Pat", "999", "St", "City", "ST", "123456", null, null)))
                .isInstanceOf(IllegalArgumentException.class);

        Medicine med = Medicine.builder().id(medId).name("Med").manufacturer("Acme").pricePaise(2000L).stockQuantity(10).build();
        PharmacyCommerceOrder order = PharmacyCommerceOrder.builder()
                .id(orderUuid).orderNumber("ORD-1").userId(uid)
                .subtotalPaise(2000L).totalPaise(7000L)
                .razorpayOrderId("order_live_1")
                .orderStatus(CommerceOrderStatus.PENDING_PAYMENT)
                .paymentStatus(CommercePaymentStatus.PENDING)
                .deliveryName("Pat").deliveryPhone("999").deliveryStreet("St")
                .deliveryCity("City").deliveryState("ST").deliveryPincode("123456")
                .items(new ArrayList<>())
                .build();
        PharmacyCommerceOrderItem line = PharmacyCommerceOrderItem.builder()
                .id(UUID.randomUUID()).order(order).medicine(med).medicineName("Med")
                .unitPricePaise(2000L).quantity(2).totalPaise(4000L).build();
        order.getItems().add(line);

        when(orderRepo.findByRazorpayOrderIdForUpdate("order_live_1")).thenReturn(Optional.of(order));
        assertThatThrownBy(() -> svc.verifyPayment(uid, null))
                .isInstanceOf(IllegalArgumentException.class);
        assertThatThrownBy(() -> svc.verifyPayment(otherUid, new VerifyPharmacyPaymentRequest("order_live_1", "pay_live_1", "bad")))
                .isInstanceOf(IllegalArgumentException.class);

        assertThatThrownBy(() -> svc.verifyPayment(uid, new VerifyPharmacyPaymentRequest("order_live_1", "pay_live_1", "bad_sig")))
                .isInstanceOf(IllegalArgumentException.class);
        assertThat(order.getPaymentStatus()).isEqualTo(CommercePaymentStatus.FAILED);

        order.setPaymentStatus(CommercePaymentStatus.PENDING);
        order.setOrderStatus(CommerceOrderStatus.PENDING_PAYMENT);
        when(medRepo.findByIdForUpdate(medId)).thenReturn(Optional.of(med));
        when(orderRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));

        Mac mac = Mac.getInstance("HmacSHA256");
        mac.init(new SecretKeySpec("super_secret_123".getBytes(StandardCharsets.UTF_8), "HmacSHA256"));
        String validSig = HexFormat.of().formatHex(mac.doFinal("order_live_1|pay_live_1".getBytes(StandardCharsets.UTF_8)));

        CommerceOrderResponse paid = svc.verifyPayment(uid, new VerifyPharmacyPaymentRequest("order_live_1", "pay_live_1", validSig));
        assertThat(paid.paymentStatus()).isEqualTo("SUCCESS");
        assertThat(med.getStockQuantity()).isEqualTo(8);
        verify(notifSvc).notifyOnce(any(), any(), any(), any(), any(), any());

        when(orderRepo.findById(orderUuid)).thenReturn(Optional.of(order));
        when(pdfSvc.generateInvoicePdf(order)).thenReturn(new byte[] {9, 8});
        assertThat(svc.getOrderDetails(uid, orderUuid).orderNumber()).isEqualTo("ORD-1");
        assertThatThrownBy(() -> svc.getOrderDetails(otherUid, orderUuid)).isInstanceOf(IllegalArgumentException.class);
        assertThat(svc.generateInvoicePdf(uid, orderUuid)).containsExactly(9, 8);
        assertThatThrownBy(() -> svc.generateInvoicePdf(otherUid, orderUuid)).isInstanceOf(IllegalArgumentException.class);
        assertThat(svc.generateInvoicePdfPublic(orderUuid)).containsExactly(9, 8);
    }
}

