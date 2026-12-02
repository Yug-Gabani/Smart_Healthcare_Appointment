// @ts-nocheck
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
    assert.equal(isAppointmentExpired(isoOffsetMinutes(-44, fixedNow), 'CONFIRMED'), false);
  });

  it('evaluates isAppointmentLive across terminal statuses, invalid dates, and -45m..+15m window', () => {
    assert.equal(isAppointmentLive(undefined, 'COMPLETED'), false);
    assert.equal(isAppointmentLive(undefined, 'CANCELLED'), false);
    assert.equal(isAppointmentLive(undefined, 'EXPIRED'), false);
    assert.equal(isAppointmentLive(undefined, 'NO_SHOW'), false);
    assert.equal(isAppointmentLive(undefined, 'BOOKED'), false);
    assert.equal(isAppointmentLive('invalid-iso', 'CONFIRMED'), false);
    assert.equal(isAppointmentLive(isoOffsetMinutes(10, fixedNow), 'CONFIRMED'), true);
    assert.equal(isAppointmentLive(isoOffsetMinutes(-30, fixedNow), 'BOOKED'), true);
    assert.equal(isAppointmentLive(isoOffsetMinutes(20, fixedNow), 'BOOKED'), false);
    assert.equal(isAppointmentLive(isoOffsetMinutes(-50, fixedNow), 'BOOKED'), false);
  });

  it('evaluates isAppointmentUpcoming across terminal statuses, invalid dates, and >15m future', () => {
    assert.equal(isAppointmentUpcoming(undefined, 'COMPLETED'), false);
    assert.equal(isAppointmentUpcoming(undefined, 'CANCELLED'), false);
    assert.equal(isAppointmentUpcoming(undefined, 'EXPIRED'), false);
    assert.equal(isAppointmentUpcoming(undefined, 'NO_SHOW'), false);
    assert.equal(isAppointmentUpcoming(undefined, 'BOOKED'), false);
    assert.equal(isAppointmentUpcoming('bad', 'BOOKED'), false);
    assert.equal(isAppointmentUpcoming(isoOffsetMinutes(30, fixedNow), 'CONFIRMED'), true);
    assert.equal(isAppointmentUpcoming(isoOffsetMinutes(10, fixedNow), 'CONFIRMED'), false);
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
    assert.equal(formatTimeRelative(isoOffsetMinutes(10, fixedNow)), 'in 10 min');
    assert.equal(formatTimeRelative(isoOffsetMinutes(-10, fixedNow)), 'Live now · in session');
    assert.equal(formatTimeRelative(isoOffsetMinutes(-120, fixedNow)), 'Missed earlier today');
    assert.equal(formatTimeRelative(isoOffsetMinutes(-24 * 60, fixedNow)), 'Missed 1 day ago');
    assert.equal(formatTimeRelative(isoOffsetMinutes(-3 * 24 * 60, fixedNow)), 'Missed 3 days ago');
    assert.equal(formatTimeRelative(isoOffsetMinutes(120, fixedNow)), 'in 2 h');
    assert.equal(formatTimeRelative(isoOffsetMinutes(24 * 60, fixedNow)), 'in 1 day');
    assert.equal(formatTimeRelative(isoOffsetMinutes(72 * 60, fixedNow)), 'in 3 days');
  });

  it('builds status details for all lifecycle states', () => {
    assert.equal(getAppointmentStatusDetails({ status: 'CANCELLED' }).key, 'CANCELLED');
    assert.equal(getAppointmentStatusDetails({ status: 'COMPLETED' }).key, 'COMPLETED');
    assert.equal(getAppointmentStatusDetails({ status: 'NO_SHOW' }).key, 'NO_SHOW');
    assert.equal(
      getAppointmentStatusDetails({ status: 'BOOKED', slotAt: isoOffsetMinutes(-60, fixedNow) }).key,
      'EXPIRED',
    );
    const live = getAppointmentStatusDetails({ status: 'CONFIRMED', slotAt: isoOffsetMinutes(5, fixedNow) });
    assert.equal(live.key, 'LIVE_NOW');
    assert.equal(live.canJoinCall, true);

    const confirmedUpcoming = getAppointmentStatusDetails({
      status: 'CONFIRMED',
      slotAt: isoOffsetMinutes(120, fixedNow),
    });
    assert.equal(confirmedUpcoming.key, 'UPCOMING');
    assert.equal(confirmedUpcoming.label, 'Confirmed');

    const bookedUpcoming = getAppointmentStatusDetails({
      status: 'BOOKED',
      slotAt: isoOffsetMinutes(120, fixedNow),
    });
    assert.equal(bookedUpcoming.key, 'UPCOMING');
    assert.equal(bookedUpcoming.label, 'Booked');
    assert.equal(bookedUpcoming.canCancel, true);
  });
});

describe('passwordValidator & phoneValidator', () => {
  it('scores password strength levels from empty to strong', () => {
    assert.equal(getPasswordStrength('').level, 'empty');
    assert.equal(getPasswordStrength('ab').level, 'weak');
    assert.equal(getPasswordStrength('Abcdefgh').level, 'fair');
    assert.equal(getPasswordStrength('Abcdefg1').level, 'good');
    const strong = getPasswordStrength('Abcdef1!');
    assert.equal(strong.level, 'strong');
    assert.equal(strong.score, 5);
    assert.equal(strong.maxScore, 5);
  });

  it('validates strong passwords across every rule', () => {
    assert.equal(validateStrongPassword('').isValid, false);
    assert.equal(validateStrongPassword('Ab1!').isValid, false);
    assert.equal(validateStrongPassword('abcdefgh1!').isValid, false);
    assert.equal(validateStrongPassword('ABCDEFGH1!').isValid, false);
    assert.equal(validateStrongPassword('Abcdefgh!').isValid, false);
    assert.equal(validateStrongPassword('Abcdefg1').isValid, false);
    assert.deepEqual(validateStrongPassword('StrongPass1!'), { isValid: true, message: '' });
  });

  it('validates optional and formatted phone numbers', () => {
    assert.equal(validatePhoneNumber(undefined).isValid, true);
    assert.equal(validatePhoneNumber(null).isValid, true);
    assert.equal(validatePhoneNumber('   ').isValid, true);
    assert.equal(validatePhoneNumber('+91 98765-43210').isValid, true);
    assert.equal(validatePhoneNumber('12345').isValid, false);
    assert.equal(validatePhoneNumber('NOT_A_PHONE').isValid, false);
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
    saveBookingDraft('', sampleDraft);
    assert.equal(loadBookingDraft(''), null);
    clearBookingDraft('');

    assert.equal(loadBookingDraft('u1'), null);

    saveBookingDraft('u1', sampleDraft);
    const loaded = loadBookingDraft('u1');
    assert.equal(loaded?.userId, 'u1');
    assert.equal(loaded?.selectedDoctorId, 'doc-1');

    // Mismatched userId inside stored JSON returns null
    store.set('pulsecare_booking_draft:u1', JSON.stringify({ ...loaded, userId: 'other' }));
    assert.equal(loadBookingDraft('u1'), null);

    // Expired draft is evicted and returns null
    store.set(
      'pulsecare_booking_draft:u1',
      JSON.stringify({ ...loaded, userId: 'u1', savedAt: Date.now() - BOOKING_DRAFT_TTL_MS - 1000 }),
    );
    assert.equal(loadBookingDraft('u1'), null);
    assert.equal(store.has('pulsecare_booking_draft:u1'), false);

    // Corrupted JSON returns null cleanly
    store.set('pulsecare_booking_draft:u1', '{bad json');
    assert.equal(loadBookingDraft('u1'), null);

    // Clear removes draft
    saveBookingDraft('u1', sampleDraft);
    clearBookingDraft('u1');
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
    assert.equal(EASE_ENTER.length, 4);
    assert.equal(EASE_EXIT.length, 4);
    assert.equal(transitionEnter.duration, 0.24);
    assert.equal(transitionExit.duration, 0.2);
    assert.ok(fadeInUp.animate);
    assert.ok(fadeIn.animate);
    assert.ok(scaleIn.animate);
    assert.ok(slideInRight.animate);
    assert.ok(staggerContainer.animate);
    assert.ok(listItem.animate);
  });
});

