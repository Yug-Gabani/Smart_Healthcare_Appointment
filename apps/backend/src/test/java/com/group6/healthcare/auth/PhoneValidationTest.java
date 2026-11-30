package com.group6.healthcare.auth;

import com.group6.healthcare.auth.dto.RegisterRequest;
import com.group6.healthcare.user.dto.UpdatePatientProfileRequest;
import com.group6.healthcare.user.entity.Role;
import jakarta.validation.ConstraintViolation;
import jakarta.validation.Validation;
import jakarta.validation.Validator;
import jakarta.validation.ValidatorFactory;
import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;

import java.util.Set;

import static org.assertj.core.api.Assertions.assertThat;

class PhoneValidationTest {

    private static ValidatorFactory validatorFactory;
    private static Validator validator;

    @BeforeAll
    static void setUpValidator() {
        validatorFactory = Validation.buildDefaultValidatorFactory();
        validator = validatorFactory.getValidator();
    }

    @AfterAll
    static void closeValidator() {
        validatorFactory.close();
    }

    @ParameterizedTest
    @ValueSource(strings = {
            "NOT_A_PHONE_NUMBER_$$$#@",
            "abc1234567",
            "12345",
            "123456789012345678",
            "+91       9",
            "++919876543210",
            "9876543210-",
            "   "
    })
    @DisplayName("RegisterRequest rejects invalid or non-numeric phone numbers")
    void registerRequestRejectsInvalidPhone(String badPhone) {
        var req = new RegisterRequest(
                "user@example.com",
                "SecurePass#123",
                "Test User",
                badPhone,
                Role.PATIENT,
                null, null, null, null
        );

        Set<ConstraintViolation<RegisterRequest>> violations = validator.validate(req);
        assertThat(violations)
                .extracting(v -> v.getPropertyPath().toString())
                .contains("phone");
    }

    @ParameterizedTest
    @ValueSource(strings = {
            "",
            "9876543210",
            "+919876543210",
            "+91 98250 12345",
            "+1 (555) 123-4567",
            "098-765-4321"
    })
    @DisplayName("RegisterRequest accepts valid phone formats and empty string")
    void registerRequestAcceptsValidPhone(String validPhone) {
        var req = new RegisterRequest(
                "user@example.com",
                "SecurePass#123",
                "Test User",
                validPhone,
                Role.PATIENT,
                null, null, null, null
        );

        Set<ConstraintViolation<RegisterRequest>> violations = validator.validate(req);
        assertThat(violations).isEmpty();
    }

    @Test
    @DisplayName("RegisterRequest accepts null phone")
    void registerRequestAcceptsNullPhone() {
        var req = new RegisterRequest(
                "user@example.com",
                "SecurePass#123",
                "Test User",
                null,
                Role.PATIENT,
                null, null, null, null
        );

        assertThat(validator.validate(req)).isEmpty();
    }

    @ParameterizedTest
    @ValueSource(strings = {
            "NOT_A_PHONE_NUMBER_$$$#@",
            "123",
            "invalid-phone"
    })
    @DisplayName("UpdatePatientProfileRequest rejects invalid phone and emergencyContactPhone")
    void updateProfileRejectsInvalidPhones(String badPhone) {
        var req = new UpdatePatientProfileRequest(
                "Test User",
                badPhone,
                null, null, null, null, null, null,
                "Emergency Contact",
                badPhone,
                null, null, null
        );

        Set<ConstraintViolation<UpdatePatientProfileRequest>> violations = validator.validate(req);
        assertThat(violations)
                .extracting(v -> v.getPropertyPath().toString())
                .contains("phone", "emergencyContactPhone");
    }

    @ParameterizedTest
    @ValueSource(strings = {
            "",
            "+91 98250 12345",
            "+919876543210",
            "9876543210"
    })
    @DisplayName("UpdatePatientProfileRequest accepts valid phone and emergencyContactPhone")
    void updateProfileAcceptsValidPhones(String validPhone) {
        var req = new UpdatePatientProfileRequest(
                "Test User",
                validPhone,
                null, null, null, null, null, null,
                "Emergency Contact",
                validPhone,
                null, null, null
        );

        assertThat(validator.validate(req)).isEmpty();
    }
}
