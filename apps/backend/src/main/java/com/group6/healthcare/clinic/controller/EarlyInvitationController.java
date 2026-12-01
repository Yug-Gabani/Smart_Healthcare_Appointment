package com.group6.healthcare.clinic.controller;

import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.clinic.dto.*;
import com.group6.healthcare.clinic.entity.EarlyConsultationInvitation;
import com.group6.healthcare.clinic.service.EarlyInvitationService;
import com.group6.healthcare.common.dto.ApiResponse;
import jakarta.validation.Valid;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.*;
import java.util.List;
import java.util.UUID;

@RestController
@RequestMapping("/api/v1/early-invitations")
public class EarlyInvitationController {
    private final EarlyInvitationService service;

    public EarlyInvitationController(EarlyInvitationService s) {
        service = s;
    }

    @GetMapping
    @PreAuthorize("hasRole('PATIENT')")
    public ApiResponse<List<EarlyConsultationInvitation>> listMine(@AuthenticationPrincipal AppUserPrincipal p) {
        return ApiResponse.ok(service.listPendingForPatient(p.getId()));
    }

    @PostMapping
    @PreAuthorize("hasRole('DOCTOR')")
    public ApiResponse<EarlyConsultationInvitation> send(@AuthenticationPrincipal AppUserPrincipal p,
            @Valid @RequestBody EarlyInvitationRequest r) {
        return ApiResponse.ok(service.send(p.getId(), r), "Invitation sent");
    }

    @PostMapping("/{id}/accept")
    @PreAuthorize("hasRole('PATIENT')")
    public ApiResponse<EarlyConsultationInvitation> accept(@AuthenticationPrincipal AppUserPrincipal p,
            @PathVariable UUID id) {
        return ApiResponse.ok(service.respond(p.getId(), id, true), "Earlier consultation accepted");
    }

    @PostMapping("/{id}/decline")
    @PreAuthorize("hasRole('PATIENT')")
    public ApiResponse<EarlyConsultationInvitation> decline(@AuthenticationPrincipal AppUserPrincipal p,
            @PathVariable UUID id) {
        return ApiResponse.ok(service.respond(p.getId(), id, false), "Original appointment preserved");
    }
}
