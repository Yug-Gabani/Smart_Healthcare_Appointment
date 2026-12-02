package com.group6.healthcare.clinic.service;

import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.clinic.controller.DoctorController;
import com.group6.healthcare.clinic.controller.HospitalController;
import com.group6.healthcare.clinic.controller.TriageController;
import com.group6.healthcare.clinic.dto.DoctorResponse;
import com.group6.healthcare.clinic.dto.HospitalResponse;
import com.group6.healthcare.clinic.dto.SlotResponse;
import com.group6.healthcare.clinic.dto.TriageRequest;
import com.group6.healthcare.clinic.entity.AppointmentWindow;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorScheduleTemplate;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.Hospital;
import com.group6.healthcare.clinic.repository.AppointmentWindowRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.HospitalRepository;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import org.junit.jupiter.api.Test;
import org.springframework.data.domain.PageImpl;
import org.springframework.test.util.ReflectionTestUtils;

import java.math.BigDecimal;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class HospitalAndDoctorServiceTest {

    @Test
    void hospitalServiceAndControllerCoverAllBranches() {
        HospitalRepository repo = mock(HospitalRepository.class);
        HospitalService service = new HospitalService(repo);

        UUID hId = UUID.randomUUID();
        Hospital h1 = Hospital.builder()
                .id(hId).name("Pulse Hospital").address("Main Rd").city("Ahmedabad").state("Gujarat")
                .specialties("Cardiology, 0, Neurology, Cardiology").build();
        Hospital h2 = Hospital.builder()
                .id(UUID.randomUUID()).name("Rural Clinic").city("Surat").state("Gujarat").specialties(null).build();

        when(repo.search(eq("Pulse"), eq("Gujarat"), eq("Ahmedabad"), eq("Cardiology"), any()))
                .thenReturn(new PageImpl<>(List.of(h1)));
        when(repo.search(eq(""), eq(""), eq(""), eq(""), any()))
                .thenReturn(new PageImpl<>(List.of(h2)));
        when(repo.findById(hId)).thenReturn(Optional.of(h1));
        when(repo.distinctStates()).thenReturn(List.of("Gujarat"));
        when(repo.distinctCities("Gujarat")).thenReturn(List.of("Ahmedabad"));
        when(repo.distinctCities("")).thenReturn(List.of());

        List<HospitalResponse> found = service.search(" Pulse ", " Gujarat ", " Ahmedabad ", " Cardiology ", 500);
        assertThat(found).hasSize(1);
        assertThat(found.get(0).specialties()).containsExactly("Cardiology", "Neurology");

        assertThat(service.search(null, null, null, null, 0)).hasSize(1);
        assertThat(service.get(hId).name()).isEqualTo("Pulse Hospital");
        assertThat(service.distinctStates()).containsExactly("Gujarat");
        assertThat(service.distinctCities(" Gujarat ")).containsExactly("Ahmedabad");
        assertThat(service.distinctCities(null)).isEmpty();

        UUID missing = UUID.randomUUID();
        when(repo.findById(missing)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> service.get(missing)).isInstanceOf(ResourceNotFoundException.class);

        HospitalController ctrl = new HospitalController(service);
        assertThat(ctrl.search(null, null, null, null, 10).data()).hasSize(1);
        assertThat(ctrl.publicSearch(null, null, 10).data()).hasSize(1);
        assertThat(ctrl.get(hId).data().id()).isEqualTo(hId);
        assertThat(ctrl.publicGet(hId).data().id()).isEqualTo(hId);
        assertThat(ctrl.states().data()).containsExactly("Gujarat");
        assertThat(ctrl.cities("Gujarat").data()).containsExactly("Ahmedabad");
    }

    @Test
    void doctorServiceAndControllersCoverSlotsReplenishAndTriageCtrl() {
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        AppointmentWindowRepository winRepo = mock(AppointmentWindowRepository.class);
        DoctorScheduleTemplateRepository tmplRepo = mock(DoctorScheduleTemplateRepository.class);
        SlotGeneratorService slotGen = mock(SlotGeneratorService.class);

        DoctorService service = new DoctorService(docRepo, slotRepo, winRepo);
        ReflectionTestUtils.setField(service, "templateRepository", tmplRepo);
        ReflectionTestUtils.setField(service, "slotGenerator", slotGen);

        UUID docId = UUID.randomUUID();
        Doctor doc = Doctor.builder()
                .id(docId).fullName("Dr. Rao").specialty("Cardiology").rating(BigDecimal.valueOf(4.9)).reviewCount(null).build();
        OffsetDateTime slotAt = OffsetDateTime.now().plusDays(1).withMinute(0).withSecond(0).withNano(0);
        DoctorSlot slot = DoctorSlot.builder()
                .id(UUID.randomUUID()).doctorId(docId).slotAt(slotAt).booked(false).active(true).build();
        AppointmentWindow win = AppointmentWindow.builder().windowStart(slotAt).capacity(6).bookedCount(6).build();

        when(docRepo.findApprovedOrderByRatingDescFullNameAsc()).thenReturn(List.of(doc));
        when(docRepo.searchByFilters("Cardiology", null)).thenReturn(List.of(doc));
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(slotRepo.findOpenSlotsLimited(eq(docId), any(), any())).thenReturn(List.of(slot));
        when(slotRepo.findActiveSlotsBetween(eq(docId), any(), any())).thenReturn(List.of(slot));
        when(slotRepo.findOpenSlots(eq(docId), any())).thenReturn(List.of(slot));
        when(tmplRepo.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(docId))
                .thenReturn(List.of(DoctorScheduleTemplate.builder().doctorId(docId).build()));
        when(winRepo.findByDoctorIdAndWindowStartBetweenOrderByWindowStart(eq(docId), any(), any()))
                .thenReturn(List.of(win));

        List<DoctorResponse> listAll = service.listDoctors(null);
        assertThat(listAll).hasSize(1);
        assertThat(service.listDoctors("Cardiology", null)).hasSize(1);
        assertThat(service.getDoctor(docId).id()).isEqualTo(docId);

        List<SlotResponse> openSlots = service.listOpenSlots(docId);
        assertThat(openSlots).hasSize(1);
        assertThat(openSlots.get(0).booked()).isTrue(); // capacity 6 == count 6

        service.replenishAllApprovedDoctors();
        service.replenishForwardSlots(doc);
        verify(slotGen, org.mockito.Mockito.atLeastOnce()).regenerate(docId, 30);

        UUID missing = UUID.randomUUID();
        when(docRepo.findById(missing)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> service.getDoctor(missing)).isInstanceOf(ResourceNotFoundException.class);
        assertThatThrownBy(() -> service.listOpenSlots(missing)).isInstanceOf(ResourceNotFoundException.class);

        DoctorController docCtrl = new DoctorController(service);
        assertThat(docCtrl.list("Cardiology", null).data()).hasSize(1);
        assertThat(docCtrl.get(docId).data().id()).isEqualTo(docId);
        assertThat(docCtrl.slots(docId).data()).hasSize(1);

        TriageService triageMock = mock(TriageService.class);
        TriageController triageCtrl = new TriageController(triageMock);
        AppUserPrincipal p = mock(AppUserPrincipal.class);
        when(p.getId()).thenReturn(UUID.randomUUID());
        triageCtrl.assess(p, new TriageRequest("Fever", List.of("fever"), 1, 2, true, false, false));
        verify(triageMock).assess(any(), any());
    }
}
