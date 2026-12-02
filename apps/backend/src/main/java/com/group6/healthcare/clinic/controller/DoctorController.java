package com.group6.healthcare.clinic.controller;

import com.group6.healthcare.clinic.dto.DoctorResponse;
import com.group6.healthcare.clinic.dto.SlotResponse;
import com.group6.healthcare.clinic.service.DoctorService;
import com.group6.healthcare.common.dto.ApiResponse;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.security.SecurityRequirement;
import io.swagger.v3.oas.annotations.tags.Tag;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;
import java.util.UUID;

@RestController
@RequestMapping("/api/v1/doctors")
@Tag(name = "Doctors", description = "Clinical directory + slot availability (FR-03, FR-04)")
@SecurityRequirement(name = "bearerAuth")
public class DoctorController {

    private final DoctorService doctorService;

    public DoctorController(DoctorService doctorService) {
        this.doctorService = doctorService;
    }

    @GetMapping
    @Operation(summary = "List doctors, optionally filtered by specialty substring, hospital id, and/or free-text query")
    public ApiResponse<List<DoctorResponse>> list(
            @RequestParam(name = "specialty", required = false) String specialty,
            @RequestParam(name = "hospitalId", required = false) UUID hospitalId,
            @RequestParam(name = "q", required = false) String q) {
        return ApiResponse.ok(doctorService.listDoctors(specialty, hospitalId, q));
    }

    /** Backwards-compatible 2-arg overload for direct Java/test callers. */
    public ApiResponse<List<DoctorResponse>> list(String specialty, UUID hospitalId) {
        return ApiResponse.ok(doctorService.listDoctors(specialty, hospitalId));
    }

    @GetMapping("/public/search")
    @Operation(summary = "Public doctor search by name, hospital, specialty, or clinical bio")
    public ApiResponse<List<DoctorResponse>> publicSearch(
            @RequestParam(name = "q", required = false) String q,
            @RequestParam(name = "limit", defaultValue = "8") int limit) {
        return ApiResponse.ok(doctorService.publicSearch(q, limit));
    }

    @GetMapping("/{id}")
    @Operation(summary = "Fetch a single doctor with the next 8 open slots")
    public ApiResponse<DoctorResponse> get(@PathVariable UUID id) {
        return ApiResponse.ok(doctorService.getDoctor(id));
    }

    @GetMapping("/{id}/slots")
    @Operation(summary = "List all open slots for a doctor (from now, ordered ascending)")
    public ApiResponse<List<SlotResponse>> slots(@PathVariable UUID id) {
        return ApiResponse.ok(doctorService.listOpenSlots(id));
    }
}
