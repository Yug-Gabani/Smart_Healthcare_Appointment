package com.group6.healthcare.clinic.controller;

import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.clinic.dto.AddSlotRequest;
import com.group6.healthcare.clinic.dto.BookAppointmentRequest;
import com.group6.healthcare.clinic.dto.BookFollowUpRequest;
import com.group6.healthcare.clinic.dto.CreateDoctorLeaveRequest;
import com.group6.healthcare.clinic.dto.CreatePrescriptionRequest;
import com.group6.healthcare.clinic.dto.CreateReviewRequest;
import com.group6.healthcare.clinic.dto.PatchAppointmentRequest;
import com.group6.healthcare.clinic.dto.PrescriptionResponse;
import com.group6.healthcare.clinic.dto.RejectDoctorRequest;
import com.group6.healthcare.clinic.dto.ReplaceScheduleRequest;
import com.group6.healthcare.clinic.dto.RescheduleAppointmentRequest;
import com.group6.healthcare.clinic.dto.SlotHoldRequest;
import com.group6.healthcare.clinic.dto.SlotHoldResponse;
import com.group6.healthcare.clinic.dto.UpdateDoctorProfileRequest;
import com.group6.healthcare.clinic.dto.UpdatePrescriptionRequest;
import com.group6.healthcare.clinic.dto.VoidPrescriptionRequest;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.service.AdminDashboardService;
import com.group6.healthcare.clinic.service.AdminDoctorService;
import com.group6.healthcare.clinic.service.AdminExportService;
import com.group6.healthcare.clinic.service.AppointmentService;
import com.group6.healthcare.clinic.service.DoctorProfileService;
import com.group6.healthcare.clinic.service.DoctorReviewService;
import com.group6.healthcare.clinic.service.DoctorService;
import com.group6.healthcare.clinic.service.PatientHistorySummaryService;
import com.group6.healthcare.clinic.service.PrescriptionPdfService;
import com.group6.healthcare.clinic.service.PrescriptionService;
import com.group6.healthcare.clinic.service.QueueManagerService;
import com.group6.healthcare.clinic.service.RedisSlotReservationService;
import org.junit.jupiter.api.Test;

import java.time.LocalDate;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class ClinicControllersDelegationTest {

    @Test
    void appointmentPrescriptionDoctorProfileSlotReviewAndAdminControllersDelegate() {
        UUID userId = UUID.randomUUID();
        UUID id = UUID.randomUUID();
        AppUserPrincipal patientP = mock(AppUserPrincipal.class);
        when(patientP.getId()).thenReturn(userId);
        when(patientP.getRole()).thenReturn("PATIENT");

        AppUserPrincipal docP = mock(AppUserPrincipal.class);
        when(docP.getId()).thenReturn(userId);
        when(docP.getRole()).thenReturn("DOCTOR");

        // 1. AppointmentController
        AppointmentService apptSvc = mock(AppointmentService.class);
        PatientHistorySummaryService histSvc = mock(PatientHistorySummaryService.class);
        QueueManagerService qSvc = mock(QueueManagerService.class);
        AppointmentController apptCtrl = new AppointmentController(apptSvc, histSvc, qSvc);

        apptCtrl.checkIn(patientP, id);
        apptCtrl.claim(docP, id);
        apptCtrl.release(docP, id);
        apptCtrl.book(patientP, new BookAppointmentRequest(id, id, id, ConsultationType.VIDEO, List.of(), id));
        apptCtrl.myAppointments(patientP);
        apptCtrl.doctorQueue(docP, "past");
        apptCtrl.doctorQueue(docP, "invalid_scope");
        apptCtrl.activeWaitingRoom(docP);
        apptCtrl.get(patientP, id);
        apptCtrl.get(docP, id);
        apptCtrl.cancel(patientP, id);
        apptCtrl.reschedule(patientP, id, new RescheduleAppointmentRequest(id));
        apptCtrl.bookFollowUp(patientP, new BookFollowUpRequest(id, id, ConsultationType.IN_PERSON));
        apptCtrl.doctorAction(docP, id, new PatchAppointmentRequest(PatchAppointmentRequest.Action.ACCEPT, null, null, null));
        apptCtrl.getPatientHistorySummary(docP, id);
        verify(apptSvc).listForDoctor(userId, AppointmentService.DoctorQueueScope.PAST);
        verify(apptSvc).listForDoctor(userId, AppointmentService.DoctorQueueScope.ACTIVE);

        // 2. PrescriptionController
        PrescriptionService rxSvc = mock(PrescriptionService.class);
        PrescriptionPdfService pdfSvc = mock(PrescriptionPdfService.class);
        PrescriptionController rxCtrl = new PrescriptionController(rxSvc, pdfSvc);
        PrescriptionResponse sampleRx = new PrescriptionResponse(
                id, id, id, "Pat", id, "Doc", "Med", "Hosp", "LIC-1",
                com.group6.healthcare.clinic.entity.PrescriptionStatus.SIGNED, OffsetDateTime.now(),
                null, null, "Notes", null, null, List.of(), OffsetDateTime.now(), OffsetDateTime.now());
        when(rxSvc.get(any(), any(), any())).thenReturn(sampleRx);
        when(pdfSvc.render(any())).thenReturn("%PDF".getBytes());

        rxCtrl.create(docP, new CreatePrescriptionRequest(id, "notes", List.of()));
        rxCtrl.update(docP, id, new UpdatePrescriptionRequest("notes", List.of()));
        rxCtrl.sign(docP, id);
        rxCtrl.voidRx(docP, id, new VoidPrescriptionRequest("typo"));
        rxCtrl.delete(docP, id);
        rxCtrl.mine(patientP);
        rxCtrl.listForAppointment(patientP, id);
        rxCtrl.listForAppointment(docP, id);
        rxCtrl.get(patientP, id);
        rxCtrl.get(docP, id);
        assertThat(rxCtrl.pdf(patientP, id).getStatusCode().value()).isEqualTo(200);
        assertThat(rxCtrl.pdf(docP, id).getStatusCode().value()).isEqualTo(200);

        // 3. DoctorProfileController
        DoctorProfileService profSvc = mock(DoctorProfileService.class);
        DoctorProfileController profCtrl = new DoctorProfileController(profSvc);
        when(profSvc.addAdHocSlot(eq(userId), any())).thenReturn(DoctorSlot.builder().id(id).doctorId(id).slotAt(OffsetDateTime.now()).build());
        profCtrl.me(docP);
        profCtrl.update(docP, new UpdateDoctorProfileRequest(null, null, null, null, null, null, null, null, null, null));
        profCtrl.resubmit(docP);
        profCtrl.replaceSchedule(docP, new ReplaceScheduleRequest(List.of()));
        profCtrl.addSlot(docP, new AddSlotRequest(OffsetDateTime.now()));
        profCtrl.deleteSlot(docP, id);
        profCtrl.listLeaves(docP);
        profCtrl.addLeave(docP, new CreateDoctorLeaveRequest(LocalDate.now(), LocalDate.now(), "trip"));
        profCtrl.deleteLeave(docP, id);

        // 4. SlotController
        RedisSlotReservationService slotSvc = mock(RedisSlotReservationService.class);
        SlotController slotCtrl = new SlotController(slotSvc);
        when(slotSvc.acquireHold(id, userId, 300L)).thenReturn(new SlotHoldResponse(id, true, true, 300L, "ok"));
        when(slotSvc.acquireHold(id, userId, 600L)).thenReturn(new SlotHoldResponse(id, false, false, 60L, "busy"));
        when(slotSvc.releaseHold(id, userId)).thenReturn(true, false);
        assertThat(slotCtrl.acquireHold(id, patientP, new SlotHoldRequest(300L)).getStatusCode().value()).isEqualTo(200);
        assertThat(slotCtrl.acquireHold(id, patientP, null).getStatusCode().value()).isEqualTo(409);
        assertThat(slotCtrl.releaseHold(id, patientP).data()).isTrue();
        assertThat(slotCtrl.releaseHold(id, patientP).data()).isFalse();
        slotCtrl.getHoldStatus(id, patientP);
        slotCtrl.getHoldStatus(id, null);

        // 5. DoctorReviewController
        DoctorReviewService revSvc = mock(DoctorReviewService.class);
        DoctorReviewController revCtrl = new DoctorReviewController(revSvc);
        revCtrl.submitReview(patientP, id, new CreateReviewRequest(5, "Great", "Kind", false));
        revCtrl.getAppointmentReview(id);
        revCtrl.getDoctorReviews(id);
        revCtrl.getLandingReviews(4);

        // 6. AdminDoctorController & AdminDashboardController
        AdminDoctorService admDocSvc = mock(AdminDoctorService.class);
        AdminDoctorController admDocCtrl = new AdminDoctorController(admDocSvc);
        admDocCtrl.list(DoctorStatus.PENDING);
        admDocCtrl.approve(docP, id);
        admDocCtrl.reject(docP, id, new RejectDoctorRequest("no"));
        admDocCtrl.suspend(docP, id, new RejectDoctorRequest("audit"));
        admDocCtrl.reinstate(docP, id);

        AdminDashboardService admDashSvc = mock(AdminDashboardService.class);
        AdminExportService admExpSvc = mock(AdminExportService.class);
        AdminDashboardController admDashCtrl = new AdminDashboardController(admDashSvc, admExpSvc);
        admDashCtrl.getOverview();
        admDashCtrl.getAnalytics(6);
        admDashCtrl.getAppointments();
        admDashCtrl.getPayments();

        // 7. DoctorController
        DoctorService docSvc = mock(DoctorService.class);
        DoctorController docCtrl = new DoctorController(docSvc);
        docCtrl.list("Cardiology", id, "Patel");
        docCtrl.list("Cardiology", id);
        docCtrl.publicSearch("Patel", 5);
        docCtrl.get(id);
        docCtrl.slots(id);
        verify(docSvc).listDoctors("Cardiology", id, "Patel");
        verify(docSvc).publicSearch("Patel", 5);
    }
}
