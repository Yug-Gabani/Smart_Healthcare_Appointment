// @ts-nocheck
function stryNS_9fa48() {
  var g = typeof globalThis === 'object' && globalThis && globalThis.Math === Math && globalThis || new Function("return this")();
  var ns = g.__stryker__ || (g.__stryker__ = {});
  if (ns.activeMutant === undefined && g.process && g.process.env && g.process.env.__STRYKER_ACTIVE_MUTANT__) {
    ns.activeMutant = g.process.env.__STRYKER_ACTIVE_MUTANT__;
  }
  function retrieveNS() {
    return ns;
  }
  stryNS_9fa48 = retrieveNS;
  return retrieveNS();
}
stryNS_9fa48();
function stryCov_9fa48() {
  var ns = stryNS_9fa48();
  var cov = ns.mutantCoverage || (ns.mutantCoverage = {
    static: {},
    perTest: {}
  });
  function cover() {
    var c = cov.static;
    if (ns.currentTestId) {
      c = cov.perTest[ns.currentTestId] = cov.perTest[ns.currentTestId] || {};
    }
    var a = arguments;
    for (var i = 0; i < a.length; i++) {
      c[a[i]] = (c[a[i]] || 0) + 1;
    }
  }
  stryCov_9fa48 = cover;
  cover.apply(null, arguments);
}
function stryMutAct_9fa48(id) {
  var ns = stryNS_9fa48();
  function isActive(id) {
    if (ns.activeMutant === id) {
      if (ns.hitCount !== void 0 && ++ns.hitCount > ns.hitLimit) {
        throw new Error('Stryker: Hit count limit reached (' + ns.hitCount + ')');
      }
      return true;
    }
    return false;
  }
  stryMutAct_9fa48 = isActive;
  return isActive(id);
}
import type { Attachment, ConsultationType, TriageAssessment } from '../types';

/**
 * Persisted booking progress, so a patient whose session expires mid-booking
 * (triage filled, slot picked, about to pay) doesn't lose their work when the
 * app bounces them through /login.
 *
 * Stored in localStorage, scoped per-user (keyed on user id) so sessions on
 * shared browsers don't bleed into each other. Expires after
 * BOOKING_DRAFT_TTL_MS so a draft left over from a demo days ago doesn't
 * resurrect itself.
 *
 * We deliberately do NOT store payment details (Razorpay credentials, OTP,
 * CVV, etc.) — nothing in this type should be sensitive if the laptop is
 * lost. Only the booking intake + triage result + slot selection.
 */

export const BOOKING_DRAFT_TTL_MS = stryMutAct_9fa48("1110") ? 24 * 60 * 60 / 1000 : (stryCov_9fa48("1110"), (stryMutAct_9fa48("1111") ? 24 * 60 / 60 : (stryCov_9fa48("1111"), (stryMutAct_9fa48("1112") ? 24 / 60 : (stryCov_9fa48("1112"), 24 * 60)) * 60)) * 1000); // 24 hours

export interface BookingDraftIntake {
  chiefComplaint: string;
  selectedSymptoms: string[];
  durationDays: number;
  painLevel: number;
  fever: boolean;
  chestPain: boolean;
  shortnessOfBreath: boolean;
}
export interface BookingDraft {
  savedAt: number; // ms epoch
  userId: string;
  step: 1 | 2 | 3;
  subStep: number;
  intake: BookingDraftIntake;
  assessment: TriageAssessment | null;
  selectedDoctorId: string;
  selectedSlotId: string;
  consultationType: ConsultationType;
  attachments: Attachment[];
  patientPhone?: string;
}
function storageKey(userId: string): string {
  if (stryMutAct_9fa48("1113")) {
    {}
  } else {
    stryCov_9fa48("1113");
    return stryMutAct_9fa48("1114") ? `` : (stryCov_9fa48("1114"), `pulsecare_booking_draft:${userId}`);
  }
}
export function saveBookingDraft(userId: string, draft: Omit<BookingDraft, 'savedAt' | 'userId'>): void {
  if (stryMutAct_9fa48("1115")) {
    {}
  } else {
    stryCov_9fa48("1115");
    if (stryMutAct_9fa48("1118") ? false : stryMutAct_9fa48("1117") ? true : stryMutAct_9fa48("1116") ? userId : (stryCov_9fa48("1116", "1117", "1118"), !userId)) return;
    try {
      if (stryMutAct_9fa48("1119")) {
        {}
      } else {
        stryCov_9fa48("1119");
        const payload: BookingDraft = stryMutAct_9fa48("1120") ? {} : (stryCov_9fa48("1120"), {
          ...draft,
          userId,
          savedAt: Date.now()
        });
        if (stryMutAct_9fa48("1121")) {
          ;
        } else {
          stryCov_9fa48("1121");
          localStorage.setItem(storageKey(userId), JSON.stringify(payload));
        }
      }
    } catch {
      // localStorage can throw in private mode or when quota is exceeded.
      // Not worth surfacing to the user — the draft is a convenience.
    }
  }
}
export function loadBookingDraft(userId: string): BookingDraft | null {
  if (stryMutAct_9fa48("1122")) {
    {}
  } else {
    stryCov_9fa48("1122");
    if (stryMutAct_9fa48("1125") ? false : stryMutAct_9fa48("1124") ? true : stryMutAct_9fa48("1123") ? userId : (stryCov_9fa48("1123", "1124", "1125"), !userId)) return null;
    try {
      if (stryMutAct_9fa48("1126")) {
        {}
      } else {
        stryCov_9fa48("1126");
        const raw = localStorage.getItem(storageKey(userId));
        if (stryMutAct_9fa48("1129") ? false : stryMutAct_9fa48("1128") ? true : stryMutAct_9fa48("1127") ? raw : (stryCov_9fa48("1127", "1128", "1129"), !raw)) return null;
        const parsed = JSON.parse(raw) as BookingDraft;
        if (stryMutAct_9fa48("1132") ? !parsed && parsed.userId !== userId : stryMutAct_9fa48("1131") ? false : stryMutAct_9fa48("1130") ? true : (stryCov_9fa48("1130", "1131", "1132"), (stryMutAct_9fa48("1133") ? parsed : (stryCov_9fa48("1133"), !parsed)) || (stryMutAct_9fa48("1135") ? parsed.userId === userId : stryMutAct_9fa48("1134") ? false : (stryCov_9fa48("1134", "1135"), parsed.userId !== userId)))) return null;
        if (stryMutAct_9fa48("1139") ? Date.now() - parsed.savedAt <= BOOKING_DRAFT_TTL_MS : stryMutAct_9fa48("1138") ? Date.now() - parsed.savedAt >= BOOKING_DRAFT_TTL_MS : stryMutAct_9fa48("1137") ? false : stryMutAct_9fa48("1136") ? true : (stryCov_9fa48("1136", "1137", "1138", "1139"), (stryMutAct_9fa48("1140") ? Date.now() + parsed.savedAt : (stryCov_9fa48("1140"), Date.now() - parsed.savedAt)) > BOOKING_DRAFT_TTL_MS)) {
          if (stryMutAct_9fa48("1141")) {
            {}
          } else {
            stryCov_9fa48("1141");
            if (stryMutAct_9fa48("1142")) {
              ;
            } else {
              stryCov_9fa48("1142");
              localStorage.removeItem(storageKey(userId));
            }
            return null;
          }
        }
        return parsed;
      }
    } catch {
      if (stryMutAct_9fa48("1143")) {
        {}
      } else {
        stryCov_9fa48("1143");
        return null;
      }
    }
  }
}
export function clearBookingDraft(userId: string): void {
  if (stryMutAct_9fa48("1144")) {
    {}
  } else {
    stryCov_9fa48("1144");
    if (stryMutAct_9fa48("1147") ? false : stryMutAct_9fa48("1146") ? true : stryMutAct_9fa48("1145") ? userId : (stryCov_9fa48("1145", "1146", "1147"), !userId)) return;
    try {
      if (stryMutAct_9fa48("1148")) {
        {}
      } else {
        stryCov_9fa48("1148");
        if (stryMutAct_9fa48("1149")) {
          ;
        } else {
          stryCov_9fa48("1149");
          localStorage.removeItem(storageKey(userId));
        }
      }
    } catch {
      /* silent */
    }
  }
}