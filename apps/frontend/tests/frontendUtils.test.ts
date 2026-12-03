import { describe, it, beforeEach, afterEach } from 'node:test';
import assert from 'node:assert/strict';

import {
  isAppointmentExpired,
  isAppointmentLive,
  isAppointmentUpcoming,
  formatAppointmentSlot,
  formatTimeRelative,
  getAppointmentStatusDetails,
} from '../src/utils/appointmentStatus.ts';
import {
  getPasswordStrength,
  validateStrongPassword,
} from '../src/utils/passwordValidator.ts';
import { validatePhoneNumber } from '../src/utils/phoneValidator.ts';
import { getDoctorInitials } from '../src/utils/doctorInitials.ts';
import {
  BOOKING_DRAFT_TTL_MS,
  saveBookingDraft,
  loadBookingDraft,
  clearBookingDraft,
} from '../src/services/bookingDraft.ts';
import {
  EASE_ENTER,
  EASE_EXIT,
  transitionEnter,
  transitionExit,
  fadeInUp,
  fadeIn,
  scaleIn,
  slideInRight,
  staggerContainer,
  listItem,
} from '../src/motion/presets.ts';

function isoOffsetMinutes(minutes: number, baseMs = Date.now()): string {
  return new Date(baseMs + minutes * 60_000).toISOString();
}

describe('appointmentStatus utilities', () => {
  const fixedNow = new Date('2026-12-02T12:00:00.000Z').getTime();
  const realDateNow = Date.now;

  beforeEach(() => {
    Date.now = () => fixedNow;
  });

  afterEach(() => {
    Date.now = realDateNow;
  });

  it('evaluates isAppointmentExpired across statuses, missing/invalid dates, and grace period', () => {
    assert.equal(isAppointmentExpired(undefined, 'EXPIRED'), true);
    assert.equal(isAppointmentExpired(undefined, 'NO_SHOW'), true);
    assert.equal(isAppointmentExpired(undefined, 'COMPLETED'), false);
    assert.equal(isAppointmentExpired(undefined, 'CANCELLED'), false);
    assert.equal(isAppointmentExpired(undefined, 'BOOKED'), false);
    assert.equal(isAppointmentExpired('not-a-date', 'BOOKED'), false);
    assert.equal(isAppointmentExpired(isoOffsetMinutes(-46, fixedNow), 'BOOKED'), true);
    assert.equal(isAppointmentExpired(isoOffsetMinutes(-45, fixedNow), 'BOOKED'), false);
    assert.equal(isAppointmentExpired(isoOffsetMinutes(-44, fixedNow), 'CONFIRMED'), false);
    assert.equal(isAppointmentExpired(new Date(fixedNow - 45 * 60_000 - 1).toISOString(), 'BOOKED'), true);
  });

  it('evaluates isAppointmentLive across terminal statuses, invalid dates, and -45m..+15m window', () => {
    assert.equal(isAppointmentLive(undefined, 'COMPLETED'), false);
    assert.equal(isAppointmentLive(undefined, 'CANCELLED'), false);
    assert.equal(isAppointmentLive(undefined, 'EXPIRED'), false);
    assert.equal(isAppointmentLive(undefined, 'NO_SHOW'), false);
    assert.equal(isAppointmentLive(undefined, 'BOOKED'), false);
    assert.equal(isAppointmentLive('invalid-iso', 'CONFIRMED'), false);
    assert.equal(isAppointmentLive(isoOffsetMinutes(15, fixedNow), 'CONFIRMED'), true);
    assert.equal(isAppointmentLive(isoOffsetMinutes(-45, fixedNow), 'BOOKED'), true);
    assert.equal(isAppointmentLive(isoOffsetMinutes(16, fixedNow), 'BOOKED'), false);
    assert.equal(isAppointmentLive(isoOffsetMinutes(-46, fixedNow), 'BOOKED'), false);
  });

  it('evaluates isAppointmentUpcoming across terminal statuses, invalid dates, and >15m future', () => {
    assert.equal(isAppointmentUpcoming(undefined, 'COMPLETED'), false);
    assert.equal(isAppointmentUpcoming(undefined, 'CANCELLED'), false);
    assert.equal(isAppointmentUpcoming(undefined, 'EXPIRED'), false);
    assert.equal(isAppointmentUpcoming(undefined, 'NO_SHOW'), false);
    assert.equal(isAppointmentUpcoming(undefined, 'BOOKED'), false);
    assert.equal(isAppointmentUpcoming('bad', 'BOOKED'), false);
    assert.equal(isAppointmentUpcoming(isoOffsetMinutes(16, fixedNow), 'CONFIRMED'), true);
    assert.equal(isAppointmentUpcoming(isoOffsetMinutes(15, fixedNow), 'CONFIRMED'), false);
  });

  it('formats appointment slots for missing, invalid, today, tomorrow, yesterday, and other days', () => {
    assert.equal(formatAppointmentSlot(undefined), 'TBA');
    assert.equal(formatAppointmentSlot('not-a-date'), 'TBA');

    const now = new Date();
    const todayIso = now.toISOString();
    assert.match(formatAppointmentSlot(todayIso), /^Today · /);

    const tomorrow = new Date(now);
    tomorrow.setDate(now.getDate() + 1);
    assert.match(formatAppointmentSlot(tomorrow.toISOString()), /^Tomorrow · /);

    const yesterday = new Date(now);
    yesterday.setDate(now.getDate() - 1);
    assert.match(formatAppointmentSlot(yesterday.toISOString()), /^Yesterday · /);

    const nextWeek = new Date(now);
    nextWeek.setDate(now.getDate() + 5);
    assert.match(formatAppointmentSlot(nextWeek.toISOString()), / · /);
  });

  it('formats relative times across all ranges', () => {
    assert.equal(formatTimeRelative(undefined), '');
    assert.equal(formatTimeRelative(isoOffsetMinutes(1, fixedNow)), 'in 1 min');
    assert.equal(formatTimeRelative(isoOffsetMinutes(15, fixedNow)), 'in 15 min');
    assert.equal(formatTimeRelative(isoOffsetMinutes(0, fixedNow)), 'Live now · in session');
    assert.equal(formatTimeRelative(isoOffsetMinutes(-45, fixedNow)), 'Live now · in session');
    assert.equal(formatTimeRelative(isoOffsetMinutes(-46, fixedNow)), 'Missed earlier today');
    assert.equal(formatTimeRelative(isoOffsetMinutes(-120, fixedNow)), 'Missed earlier today');
    assert.equal(formatTimeRelative(isoOffsetMinutes(-24 * 60, fixedNow)), 'Missed 1 day ago');
    assert.equal(formatTimeRelative(isoOffsetMinutes(-2 * 24 * 60, fixedNow)), 'Missed 2 days ago');
    assert.equal(formatTimeRelative(isoOffsetMinutes(-3 * 24 * 60, fixedNow)), 'Missed 3 days ago');
    assert.equal(formatTimeRelative(isoOffsetMinutes(16, fixedNow)), 'in 0 h');
    assert.equal(formatTimeRelative(isoOffsetMinutes(120, fixedNow)), 'in 2 h');
    assert.equal(formatTimeRelative(isoOffsetMinutes(23 * 60, fixedNow)), 'in 23 h');
    assert.equal(formatTimeRelative(isoOffsetMinutes(24 * 60, fixedNow)), 'in 1 day');
    assert.equal(formatTimeRelative(isoOffsetMinutes(48 * 60, fixedNow)), 'in 2 days');
    assert.equal(formatTimeRelative(isoOffsetMinutes(72 * 60, fixedNow)), 'in 3 days');
  });

  it('builds status details for all lifecycle states', () => {
    assert.deepEqual(getAppointmentStatusDetails({ status: 'CANCELLED' }), {
      key: 'CANCELLED',
      label: 'Cancelled',
      badgeColor: '#dc2626',
      badgeBg: '#fef2f2',
      badgeBorder: '#fecaca',
      timeContext: 'Appointment cancelled',
      canJoinCall: false,
      canCancel: false,
      isPast: true,
      description: 'Consultation was cancelled. Slot was released.',
    });
    assert.deepEqual(getAppointmentStatusDetails({ status: 'COMPLETED' }), {
      key: 'COMPLETED',
      label: 'Completed',
      badgeColor: '#059669',
      badgeBg: '#ecfdf5',
      badgeBorder: 'rgba(15, 23, 42, 0.09)',
      timeContext: 'Consultation completed',
      canJoinCall: false,
      canCancel: false,
      isPast: true,
      description: 'Consultation finished successfully. Clinical records and meeting summary available.',
    });
    assert.deepEqual(getAppointmentStatusDetails({ status: 'NO_SHOW' }), {
      key: 'NO_SHOW',
      label: 'Missed (No-show)',
      badgeColor: '#d97706',
      badgeBg: '#fffbeb',
      badgeBorder: '#fde68a',
      timeContext: 'Patient did not attend',
      canJoinCall: false,
      canCancel: false,
      isPast: true,
      description: 'Clinician marked as no-show. The consultation window has closed.',
    });
    assert.deepEqual(
      getAppointmentStatusDetails({ status: 'BOOKED', slotAt: isoOffsetMinutes(-60, fixedNow) }),
      {
        key: 'EXPIRED',
        label: 'Missed / Expired',
        badgeColor: '#b91c1c',
        badgeBg: '#fef2f2',
        badgeBorder: '#fecaca',
        timeContext: 'Missed earlier today',
        canJoinCall: false,
        canCancel: false,
        isPast: true,
        description: 'The scheduled consultation time has passed without attendance. The room is closed.',
      },
    );
    assert.deepEqual(
      getAppointmentStatusDetails({ status: 'CONFIRMED', slotAt: isoOffsetMinutes(5, fixedNow) }),
      {
        key: 'LIVE_NOW',
        label: 'Live now',
        badgeColor: '#059669',
        badgeBg: '#ecfdf5',
        badgeBorder: 'rgba(15, 23, 42, 0.09)',
        timeContext: 'Consultation window open',
        canJoinCall: true,
        canCancel: false,
        isPast: false,
        description: 'Your physician is available or in session. Click to enter the video room.',
      },
    );
    assert.deepEqual(
      getAppointmentStatusDetails({ status: 'CONFIRMED', slotAt: isoOffsetMinutes(120, fixedNow) }),
      {
        key: 'UPCOMING',
        label: 'Confirmed',
        badgeColor: '#0f766e',
        badgeBg: '#eaf6f2',
        badgeBorder: 'rgba(15, 23, 42, 0.09)',
        timeContext: 'in 2 h',
        canJoinCall: false,
        canCancel: true,
        isPast: false,
        description: 'Scheduled on medical roster. Waiting for session start.',
      },
    );
    assert.deepEqual(
      getAppointmentStatusDetails({ status: 'BOOKED', slotAt: isoOffsetMinutes(120, fixedNow) }),
      {
        key: 'UPCOMING',
        label: 'Booked',
        badgeColor: '#0f766e',
        badgeBg: '#eaf6f2',
        badgeBorder: 'rgba(15, 23, 42, 0.09)',
        timeContext: 'in 2 h',
        canJoinCall: false,
        canCancel: true,
        isPast: false,
        description: 'Scheduled on medical roster. Waiting for session start.',
      },
    );
  });
});

describe('passwordValidator & phoneValidator', () => {
  it('scores password strength levels from empty to strong', () => {
    const empty = getPasswordStrength('');
    assert.equal(empty.level, 'empty');
    assert.equal(empty.label, '');
    assert.equal(empty.score, 0);
    assert.equal(empty.maxScore, 5);
    assert.deepEqual(
      empty.requirements.map(r => [r.id, r.label, r.met]),
      [
        ['length', '8+ characters', false],
        ['uppercase', 'Uppercase (A-Z)', false],
        ['lowercase', 'Lowercase (a-z)', false],
        ['number', 'Number (0-9)', false],
        ['special', 'Symbol (!@#$...)', false],
      ],
    );

    const weak1 = getPasswordStrength('a');
    assert.equal(weak1.level, 'weak');
    assert.equal(weak1.label, 'Weak');
    assert.equal(weak1.score, 1);

    const weak2 = getPasswordStrength('Ab');
    assert.equal(weak2.level, 'weak');
    assert.equal(weak2.label, 'Weak');
    assert.equal(weak2.score, 2);

    const fair = getPasswordStrength('Abcdefgh');
    assert.equal(fair.level, 'fair');
    assert.equal(fair.label, 'Fair');
    assert.equal(fair.score, 3);

    const good = getPasswordStrength('Abcdefg1');
    assert.equal(good.level, 'good');
    assert.equal(good.label, 'Good');
    assert.equal(good.score, 4);

    const strong = getPasswordStrength('Abcdef1!');
    assert.equal(strong.level, 'strong');
    assert.equal(strong.label, 'Strong');
    assert.equal(strong.score, 5);
    assert.equal(strong.maxScore, 5);
    assert.ok(strong.requirements.every(r => r.met));
  });

  it('validates strong passwords across every rule', () => {
    assert.deepEqual(validateStrongPassword(''), { isValid: false, message: 'Password is required' });
    assert.deepEqual(validateStrongPassword('Ab1!def'), {
      isValid: false,
      message: 'Password must be at least 8 characters long',
    });
    assert.deepEqual(validateStrongPassword('abcdefgh1!'), {
      isValid: false,
      message: 'Password must contain at least one uppercase letter',
    });
    assert.deepEqual(validateStrongPassword('ABCDEFGH1!'), {
      isValid: false,
      message: 'Password must contain at least one lowercase letter',
    });
    assert.deepEqual(validateStrongPassword('Abcdefgh!'), {
      isValid: false,
      message: 'Password must contain at least one number',
    });
    assert.deepEqual(validateStrongPassword('Abcdefg1'), {
      isValid: false,
      message: 'Password must contain at least one special character',
    });
    assert.deepEqual(validateStrongPassword('StrongPass1!'), { isValid: true, message: '' });
  });

  it('validates optional and formatted phone numbers', () => {
    assert.deepEqual(validatePhoneNumber(undefined), { isValid: true, message: '' });
    assert.deepEqual(validatePhoneNumber(null), { isValid: true, message: '' });
    assert.deepEqual(validatePhoneNumber('   '), { isValid: true, message: '' });
    assert.deepEqual(validatePhoneNumber('1234567'), { isValid: true, message: '' });
    assert.deepEqual(validatePhoneNumber('+123456789012345'), { isValid: true, message: '' });
    assert.deepEqual(validatePhoneNumber('+91 (987) 654-3210'), { isValid: true, message: '' });
    assert.deepEqual(validatePhoneNumber('123456'), {
      isValid: false,
      message: 'Please enter a valid phone number (7–15 digits, optional + prefix)',
    });
    assert.deepEqual(validatePhoneNumber('1234567890123456'), {
      isValid: false,
      message: 'Please enter a valid phone number (7–15 digits, optional + prefix)',
    });
    assert.deepEqual(validatePhoneNumber('NOT_A_PHONE'), {
      isValid: false,
      message: 'Please enter a valid phone number (7–15 digits, optional + prefix)',
    });
  });
});

describe('bookingDraft localStorage persistence', () => {
  let store: Map<string, string>;
  let shouldThrow = false;
  const origLocalStorage = (globalThis as Record<string, unknown>).localStorage;

  beforeEach(() => {
    store = new Map();
    shouldThrow = false;
    (globalThis as Record<string, unknown>).localStorage = {
      getItem: (k: string) => {
        if (shouldThrow) throw new Error('storage disabled');
        return store.get(k) ?? null;
      },
      setItem: (k: string, v: string) => {
        if (shouldThrow) throw new Error('quota exceeded');
        store.set(k, v);
      },
      removeItem: (k: string) => {
        if (shouldThrow) throw new Error('storage disabled');
        store.delete(k);
      },
    };
  });

  afterEach(() => {
    (globalThis as Record<string, unknown>).localStorage = origLocalStorage;
  });

  const sampleDraft = {
    step: 2 as const,
    subStep: 1,
    intake: {
      chiefComplaint: 'Fever',
      selectedSymptoms: ['Chills'],
      durationDays: 2,
      painLevel: 4,
      fever: true,
      chestPain: false,
      shortnessOfBreath: false,
    },
    assessment: null,
    selectedDoctorId: 'doc-1',
    selectedSlotId: 'slot-1',
    consultationType: 'VIDEO' as const,
    attachments: [],
    patientPhone: '+919999999999',
  };

  it('saves, loads, expires, and clears per-user drafts safely', () => {
    assert.equal(BOOKING_DRAFT_TTL_MS, 24 * 60 * 60 * 1000);
    saveBookingDraft('', sampleDraft);
    assert.equal(store.size, 0);
    assert.equal(loadBookingDraft(''), null);
    clearBookingDraft('');

    assert.equal(loadBookingDraft('u1'), null);

    const realDateNow = Date.now;
    Date.now = () => 1_700_000_000_000;
    try {
      saveBookingDraft('u1', sampleDraft);
      const rawSaved = store.get('pulsecare_booking_draft:u1');
      assert.ok(rawSaved);
      const loaded = loadBookingDraft('u1');
      assert.equal(loaded?.userId, 'u1');
      assert.equal(loaded?.savedAt, 1_700_000_000_000);
      assert.equal(loaded?.selectedDoctorId, 'doc-1');

      // Exactly at TTL boundary remains valid
      store.set(
        'pulsecare_booking_draft:u1',
        JSON.stringify({ ...loaded, userId: 'u1', savedAt: Date.now() - BOOKING_DRAFT_TTL_MS }),
      );
      assert.equal(loadBookingDraft('u1')?.userId, 'u1');

      // Mismatched userId inside stored JSON returns null
      store.set('pulsecare_booking_draft:u1', JSON.stringify({ ...loaded, userId: 'other' }));
      assert.equal(loadBookingDraft('u1'), null);

      // Expired draft (TTL + 1ms) is evicted and returns null
      store.set(
        'pulsecare_booking_draft:u1',
        JSON.stringify({ ...loaded, userId: 'u1', savedAt: Date.now() - BOOKING_DRAFT_TTL_MS - 1 }),
      );
      assert.equal(loadBookingDraft('u1'), null);
      assert.equal(store.has('pulsecare_booking_draft:u1'), false);
    } finally {
      Date.now = realDateNow;
    }

    // Corrupted JSON returns null cleanly
    store.set('pulsecare_booking_draft:u1', '{bad json');
    assert.equal(loadBookingDraft('u1'), null);

    // Clear removes draft
    saveBookingDraft('u1', sampleDraft);
    assert.equal(store.has('pulsecare_booking_draft:u1'), true);
    clearBookingDraft('u1');
    assert.equal(store.has('pulsecare_booking_draft:u1'), false);
    assert.equal(loadBookingDraft('u1'), null);

    // Storage exceptions are swallowed gracefully
    shouldThrow = true;
    saveBookingDraft('u1', sampleDraft);
    assert.equal(loadBookingDraft('u1'), null);
    clearBookingDraft('u1');
  });
});

describe('motion presets', () => {
  it('exports valid easing and variant presets', () => {
    assert.deepEqual(EASE_ENTER, [0.22, 1, 0.36, 1]);
    assert.deepEqual(EASE_EXIT, [0.4, 0, 0.2, 1]);
    assert.deepEqual(transitionEnter, { duration: 0.24, ease: EASE_ENTER });
    assert.deepEqual(transitionExit, { duration: 0.2, ease: EASE_EXIT });
    assert.deepEqual(fadeInUp, {
      initial: { opacity: 0, y: 8 },
      animate: { opacity: 1, y: 0, transition: { duration: 0.24, ease: EASE_ENTER } },
      exit: { opacity: 0, y: 8, transition: { duration: 0.2, ease: EASE_EXIT } },
    });
    assert.deepEqual(fadeIn, {
      initial: { opacity: 0 },
      animate: { opacity: 1, transition: { duration: 0.18, ease: EASE_ENTER } },
      exit: { opacity: 0, transition: { duration: 0.15, ease: EASE_EXIT } },
    });
    assert.deepEqual(scaleIn, {
      initial: { opacity: 0, scale: 0.96 },
      animate: { opacity: 1, scale: 1, transition: { duration: 0.22, ease: EASE_ENTER } },
      exit: { opacity: 0, scale: 0.96, transition: { duration: 0.18, ease: EASE_EXIT } },
    });
    assert.deepEqual(slideInRight, {
      initial: { x: 24, opacity: 0 },
      animate: { x: 0, opacity: 1, transition: { duration: 0.26, ease: EASE_ENTER } },
      exit: { x: 24, opacity: 0, transition: { duration: 0.22, ease: EASE_EXIT } },
    });
    assert.deepEqual(staggerContainer, {
      initial: {},
      animate: { transition: { staggerChildren: 0.04, delayChildren: 0.05 } },
      exit: { transition: { staggerChildren: 0.03, staggerDirection: -1 } },
    });
    assert.deepEqual(listItem, {
      initial: { opacity: 0, y: 6 },
      animate: { opacity: 1, y: 0, transition: { duration: 0.2, ease: EASE_ENTER } },
      exit: { opacity: 0, y: 6, transition: { duration: 0.16, ease: EASE_EXIT } },
    });
  });
});

describe('doctorInitials helper', () => {
  it('extracts two-letter initials while ignoring Dr. prefix and credentials', () => {
    assert.equal(getDoctorInitials('Dr. Robert Chen, FACC'), 'RC');
    assert.equal(getDoctorInitials('Dr. Vikram Nair, DM'), 'VN');
    assert.equal(getDoctorInitials('dr. Aditya Krishnamurthy, MD Psych'), 'AK');
    assert.equal(getDoctorInitials('Kavita Shah'), 'KS');
    assert.equal(getDoctorInitials('Dr. Priya'), 'P');
    assert.equal(getDoctorInitials('Dr.'), 'D');
    assert.equal(getDoctorInitials(', MD'), 'D');
    assert.equal(getDoctorInitials('   '), 'D');
    assert.equal(getDoctorInitials(''), 'D');
    assert.equal(getDoctorInitials(null), 'D');
    assert.equal(getDoctorInitials(undefined), 'D');
  });
});

