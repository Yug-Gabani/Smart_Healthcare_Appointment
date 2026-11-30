export interface PhoneValidationResult {
  isValid: boolean;
  message: string;
}

const PHONE_REGEX = /^(?:|(?=(?:.*\d){7,15})\+?[0-9][0-9\s\-()]{5,18}[0-9])$/;

export function validatePhoneNumber(
  phone: string | undefined | null,
  fieldLabel = 'Phone number',
): PhoneValidationResult {
  if (!phone || !phone.trim()) {
    return { isValid: true, message: '' };
  }
  const trimmed = phone.trim();
  if (trimmed.length > 50 || !PHONE_REGEX.test(trimmed)) {
    return {
      isValid: false,
      message: `${fieldLabel} must be 7–15 digits (e.g. +91 98250 12345)`,
    };
  }
  return { isValid: true, message: '' };
}
