package com.group6.healthcare.clinic.service;

import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.clinic.controller.PatientOrdersController;
import com.group6.healthcare.clinic.controller.PharmacyController;
import com.group6.healthcare.clinic.dto.CancelOrderRequest;
import com.group6.healthcare.clinic.dto.CreateOrderRequest;
import com.group6.healthcare.clinic.dto.PharmacyOrderResponse;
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
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.test.util.ReflectionTestUtils;

import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class PharmacyOrderServiceTest {

    private PharmacyOrderRepository orderRepo;
    private PrescriptionRepository rxRepo;
    private PrescriptionItemRepository itemRepo;
    private DoctorRepository doctorRepo;
    private UserRepository userRepo;
    private UserNotificationService notificationService;
    private PharmacyOrderService service;

    private UUID patientId;
    private UUID doctorId;
    private UUID pharmacistId;
    private UUID rxId;

    @BeforeEach
    void setUp() {
        orderRepo = mock(PharmacyOrderRepository.class);
        rxRepo = mock(PrescriptionRepository.class);
        itemRepo = mock(PrescriptionItemRepository.class);
        doctorRepo = mock(DoctorRepository.class);
        userRepo = mock(UserRepository.class);
        notificationService = mock(UserNotificationService.class);
        service = new PharmacyOrderService(orderRepo, rxRepo, itemRepo, doctorRepo, userRepo);
        ReflectionTestUtils.setField(service, "notificationService", notificationService);

        patientId = UUID.randomUUID();
        doctorId = UUID.randomUUID();
        pharmacistId = UUID.randomUUID();
        rxId = UUID.randomUUID();

        when(orderRepo.save(any(PharmacyOrder.class))).thenAnswer(inv -> {
            PharmacyOrder o = inv.getArgument(0);
            if (o.getId() == null) o.setId(UUID.randomUUID());
            return o;
        });
    }

    @Test
    void fullOrderLifecycleCreateDispensePickupAndHydration() {
        Prescription rx = Prescription.builder()
                .id(rxId).patientId(patientId).doctorId(doctorId).status(PrescriptionStatus.SIGNED).notes("Take water").build();
        Doctor doc = Doctor.builder().id(doctorId).fullName("Dr. Shah").specialty("Cardiology").build();
        PrescriptionItem item = PrescriptionItem.builder()
                .id(UUID.randomUUID()).prescriptionId(rxId).drugName("Aspirin").dose("75mg")
                .frequency("1-0-0").duration("30d").mealTimingCsv("AFTER_BREAKFAST").build();

        when(rxRepo.findById(rxId)).thenReturn(Optional.of(rx));
        when(orderRepo.findActiveByPrescriptionId(rxId)).thenReturn(List.of());
        when(doctorRepo.findById(doctorId)).thenReturn(Optional.of(doc));
        when(itemRepo.findByPrescriptionIdOrderByPositionAsc(rxId)).thenReturn(List.of(item));
        when(userRepo.findById(patientId)).thenReturn(Optional.of(User.builder().id(patientId).fullName("Patient A").build()));
        when(userRepo.findById(pharmacistId)).thenReturn(Optional.of(User.builder().id(pharmacistId).fullName("Pharma B").build()));

        PharmacyOrderResponse created = service.createOrder(patientId, rxId);
        assertThat(created.status()).isEqualTo(PharmacyOrderStatus.NEW);
        assertThat(created.doctorName()).isEqualTo("Dr. Shah");
        assertThat(created.items()).hasSize(1);
        assertThat(created.items().get(0).mealTimings()).containsExactly(MealTiming.AFTER_BREAKFAST);

        PharmacyOrder orderEntity = PharmacyOrder.builder()
                .id(created.id()).prescriptionId(rxId).patientId(patientId).status(PharmacyOrderStatus.NEW).build();
        when(orderRepo.findById(created.id())).thenReturn(Optional.of(orderEntity));
        when(orderRepo.findByPatientIdOrderByCreatedAtDesc(patientId)).thenReturn(List.of(orderEntity));
        when(orderRepo.findByStatus(PharmacyOrderStatus.NEW)).thenReturn(List.of(orderEntity));

        assertThat(service.listMine(patientId)).hasSize(1);
        assertThat(service.listByStatus(PharmacyOrderStatus.NEW)).hasSize(1);
        assertThat(service.getOne(created.id()).id()).isEqualTo(created.id());

        PharmacyOrderResponse dispensed = service.dispense(pharmacistId, created.id());
        assertThat(dispensed.status()).isEqualTo(PharmacyOrderStatus.DISPENSED);
        verify(notificationService).notifyOnce(any(), any(), any(), any(), any(), any());

        orderEntity.setPharmacistId(null); // cover pharmacistId null branch in markPickedUp
        PharmacyOrderResponse pickedUp = service.markPickedUp(pharmacistId, created.id());
        assertThat(pickedUp.status()).isEqualTo(PharmacyOrderStatus.PICKED_UP);

        when(orderRepo.findActiveByPrescriptionIds(List.of(rxId))).thenReturn(List.of(orderEntity));
        Map<UUID, PharmacyOrderStatus> statusMap = service.activeStatusByPrescription(List.of(rxId));
        assertThat(statusMap).containsEntry(rxId, PharmacyOrderStatus.PICKED_UP);
        assertThat(service.activeStatusByPrescription(List.of())).isEmpty();
        assertThat(service.activeStatusByPrescription(null)).isEmpty();
    }

    @Test
    void validationErrorsAndCancellationBranches() {
        when(rxRepo.findById(rxId)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> service.createOrder(patientId, rxId)).isInstanceOf(ResourceNotFoundException.class);

        Prescription otherRx = Prescription.builder().id(rxId).patientId(UUID.randomUUID()).status(PrescriptionStatus.SIGNED).build();
        when(rxRepo.findById(rxId)).thenReturn(Optional.of(otherRx));
        assertThatThrownBy(() -> service.createOrder(patientId, rxId)).isInstanceOf(BusinessRuleException.class);

        Prescription draftRx = Prescription.builder().id(rxId).patientId(patientId).status(PrescriptionStatus.DRAFT).build();
        when(rxRepo.findById(rxId)).thenReturn(Optional.of(draftRx));
        assertThatThrownBy(() -> service.createOrder(patientId, rxId)).isInstanceOf(BusinessRuleException.class);

        Prescription signedRx = Prescription.builder().id(rxId).patientId(patientId).status(PrescriptionStatus.SIGNED).build();
        when(rxRepo.findById(rxId)).thenReturn(Optional.of(signedRx));
        when(orderRepo.findActiveByPrescriptionId(rxId)).thenReturn(List.of(PharmacyOrder.builder().build()));
        assertThatThrownBy(() -> service.createOrder(patientId, rxId)).isInstanceOf(BusinessRuleException.class);

        UUID orderId = UUID.randomUUID();
        when(orderRepo.findById(orderId)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> service.getOne(orderId)).isInstanceOf(ResourceNotFoundException.class);

        PharmacyOrder newOrder = PharmacyOrder.builder().id(orderId).prescriptionId(rxId).patientId(patientId).status(PharmacyOrderStatus.NEW).build();
        when(orderRepo.findById(orderId)).thenReturn(Optional.of(newOrder));
        assertThatThrownBy(() -> service.cancelByPatient(UUID.randomUUID(), orderId, "x")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> service.markPickedUp(pharmacistId, orderId)).isInstanceOf(BusinessRuleException.class);

        PharmacyOrderResponse cancelledByPatient = service.cancelByPatient(patientId, orderId, "  Changed mind ");
        assertThat(cancelledByPatient.status()).isEqualTo(PharmacyOrderStatus.CANCELLED);
        assertThat(cancelledByPatient.cancelledReason()).isEqualTo("Changed mind");

        assertThatThrownBy(() -> service.cancelByPatient(patientId, orderId, "")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> service.dispense(pharmacistId, orderId)).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> service.cancelByPharmacist(pharmacistId, orderId, "dup")).isInstanceOf(BusinessRuleException.class);

        PharmacyOrder dispensedOrder = PharmacyOrder.builder().id(orderId).prescriptionId(rxId).patientId(patientId).status(PharmacyOrderStatus.DISPENSED).build();
        when(orderRepo.findById(orderId)).thenReturn(Optional.of(dispensedOrder));
        assertThat(service.cancelByPharmacist(pharmacistId, orderId, "  ").cancelledReason()).isNull();

        PharmacyOrder pickedUpOrder = PharmacyOrder.builder().id(orderId).prescriptionId(rxId).patientId(patientId).status(PharmacyOrderStatus.PICKED_UP).build();
        when(orderRepo.findById(orderId)).thenReturn(Optional.of(pickedUpOrder));
        assertThatThrownBy(() -> service.cancelByPharmacist(pharmacistId, orderId, "late")).isInstanceOf(BusinessRuleException.class);
    }

    @Test
    void controllersDelegateCleanly() {
        PharmacyOrderService mockSvc = mock(PharmacyOrderService.class);
        PharmacyController pharmaCtrl = new PharmacyController(mockSvc);
        PatientOrdersController patientCtrl = new PatientOrdersController(mockSvc);

        AppUserPrincipal patientPrincipal = mock(AppUserPrincipal.class);
        when(patientPrincipal.getId()).thenReturn(patientId);
        AppUserPrincipal pharmaPrincipal = mock(AppUserPrincipal.class);
        when(pharmaPrincipal.getId()).thenReturn(pharmacistId);

        UUID orderId = UUID.randomUUID();
        pharmaCtrl.list(PharmacyOrderStatus.NEW);
        pharmaCtrl.get(orderId);
        pharmaCtrl.dispense(pharmaPrincipal, orderId);
        pharmaCtrl.pickup(pharmaPrincipal, orderId);
        pharmaCtrl.cancel(pharmaPrincipal, orderId, null);
        pharmaCtrl.cancel(pharmaPrincipal, orderId, new CancelOrderRequest("Out of stock"));

        patientCtrl.listMine(patientPrincipal);
        patientCtrl.create(patientPrincipal, new CreateOrderRequest(rxId));
        patientCtrl.cancel(patientPrincipal, orderId, null);
        patientCtrl.cancel(patientPrincipal, orderId, new CancelOrderRequest("No longer needed"));
    }
}

