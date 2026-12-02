// @ts-nocheck
import React, { useEffect, useState, useCallback, useRef } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import { Video, Bell, X, ArrowRight, Clock } from 'lucide-react';
import { appointmentsApi } from '../services/api';
import { isAppointmentLive } from '../utils/appointmentStatus';
import type { Appointment, User } from '../types';

interface AppointmentReminderBannerProps {
  currentUser: User | null;
}

/**
 * Web Audio API synthesized notification chime.
 * Produces an elegant, reliable two-tone hospital/telehealth alert without external mp3 dependencies.
 */
export function playNotificationChime() {
  try {
    const AudioCtx = window.AudioContext || (window as any).webkitAudioContext;
    if (!AudioCtx) return;
    const ctx: AudioContext = new AudioCtx();
    let closed = false;
    let fallbackTimer: ReturnType<typeof setTimeout> | null = null;

    const osc1 = ctx.createOscillator();
    const gain1 = ctx.createGain();
    const osc2 = ctx.createOscillator();
    const gain2 = ctx.createGain();

    const closeContext = () => {
      if (closed) return;
      closed = true;
      if (fallbackTimer !== null) {
        clearTimeout(fallbackTimer);
        fallbackTimer = null;
      }
      try {
        osc1.disconnect();
        gain1.disconnect();
        osc2.disconnect();
        gain2.disconnect();
      } catch {
        // Ignore disconnect errors on already-disposed nodes
      }
      if (ctx.state !== 'closed') {
        ctx.close().catch(() => {});
      }
    };

    if (ctx.state === 'suspended') {
      ctx.resume().catch(() => {});
    }

    const now = ctx.currentTime;

    // First tone (E5 ~ 659.25Hz)
    osc1.type = 'sine';
    osc1.frequency.setValueAtTime(659.25, now);
    gain1.gain.setValueAtTime(0.25, now);
    gain1.gain.exponentialRampToValueAtTime(0.001, now + 0.35);
    osc1.connect(gain1);
    gain1.connect(ctx.destination);
    osc1.start(now);
    osc1.stop(now + 0.35);

    // Second tone (A5 ~ 880Hz)
    osc2.type = 'sine';
    osc2.frequency.setValueAtTime(880, now + 0.18);
    gain2.gain.setValueAtTime(0.3, now + 0.18);
    gain2.gain.exponentialRampToValueAtTime(0.001, now + 0.65);
    osc2.connect(gain2);
    gain2.connect(ctx.destination);
    osc2.onended = closeContext;
    fallbackTimer = setTimeout(closeContext, 900);
    osc2.start(now + 0.18);
    osc2.stop(now + 0.65);
  } catch (err) {
    console.warn('Audio chime could not be played:', err);
  }
}

export const AppointmentReminderBanner: React.FC<AppointmentReminderBannerProps> = ({ currentUser }) => {
  const navigate = useNavigate();
  const location = useLocation();

  const [activeAppointment, setActiveAppointment] = useState<Appointment | null>(null);
  const [timeStatus, setTimeStatus] = useState<string>('');
  const [isImminent, setIsImminent] = useState<boolean>(false);
  const [dismissedApptId, setDismissedApptId] = useState<string | null>(null);

  const chimePlayedRef = useRef<Set<string>>(new Set());

  // Request browser notification permission once user interacts
  const requestNotificationPermission = useCallback(async () => {
    if ('Notification' in window && Notification.permission === 'default') {
      try {
        await Notification.requestPermission();
      } catch (e) {
        // Ignore permission failure
      }
    }
  }, []);

  const triggerDesktopNotification = useCallback((appt: Appointment, msg: string) => {
    if ('Notification' in window && Notification.permission === 'granted') {
      try {
        const title = 'PulseCare: Consultation Reminder';
        const partnerName = currentUser?.role === 'DOCTOR'
          ? (appt.patientName || 'Patient')
          : (appt.doctorName || 'Doctor');
        new Notification(title, {
          body: `${msg} with ${partnerName}. Click to join.`,
          icon: '/favicon.ico',
        });
      } catch (e) {
        console.warn('Notification error:', e);
      }
    }
  }, [currentUser]);

  const checkUpcomingAppointments = useCallback(async () => {
    if (!currentUser) {
      setActiveAppointment(null);
      return;
    }

    try {
      let appointments: Appointment[] = [];
      if (currentUser.role === 'DOCTOR') {
        appointments = await appointmentsApi.doctorQueue('active');
      } else if (currentUser.role === 'PATIENT') {
        appointments = await appointmentsApi.mine();
      }

      if (!appointments || appointments.length === 0) {
        setActiveAppointment(null);
        return;
      }

      const now = new Date().getTime();

      // Find all active/imminent appointments across multiple slots, prioritizing:
      // 1) DOCTOR_READY / CLAIMED, 2) PENDING early invitation, 3) CHECK_IN_OPEN,
      // 4) WAITING, 5) live or starting within 60m (earliest first).
      const eligible = appointments.filter(appt => {
        if (appt.status === 'CANCELLED' || appt.status === 'COMPLETED' || appt.status === 'EXPIRED' || appt.status === 'NO_SHOW') {
          return false;
        }
        const anchor = appt.windowStart || appt.slotAt;
        if (!anchor) return false;
        if (
          appt.queueStatus === 'DOCTOR_READY' ||
          appt.queueStatus === 'CLAIMED' ||
          appt.earlyInvitationStatus === 'PENDING' ||
          appt.queueStatus === 'WAITING' ||
          appt.queueStatus === 'CHECK_IN_OPEN'
        ) {
          return true;
        }
        if (isAppointmentLive(anchor, appt.status)) return true;
        const diffMins = (new Date(anchor).getTime() - now) / (1000 * 60);
        return diffMins > 0 && diffMins <= 60;
      });

      const priorityRank = (a: Appointment): number => {
        if (a.queueStatus === 'DOCTOR_READY' || a.queueStatus === 'CLAIMED') return 0;
        if (a.earlyInvitationStatus === 'PENDING') return 1;
        if ((a.queueStatus === 'CHECK_IN_OPEN' || a.eligibleForWaitingRoom) && !a.checkedInAt) return 2;
        if (a.queueStatus === 'WAITING') return 3;
        return 4;
      };

      eligible.sort((a, b) => {
        const rankDiff = priorityRank(a) - priorityRank(b);
        if (rankDiff !== 0) return rankDiff;
        const tA = new Date((a.windowStart || a.slotAt)!).getTime();
        const tB = new Date((b.windowStart || b.slotAt)!).getTime();
        return tA - tB;
      });

      const candidate = eligible[0];

      if (!candidate) {
        setActiveAppointment(null);
        return;
      }

      const anchorTime = new Date((candidate.windowStart || candidate.slotAt)!).getTime();
      const diffMinutes = Math.round((anchorTime - now) / (1000 * 60));

      let statusMsg = '';
      let imminent = false;

      if (candidate.queueStatus === 'DOCTOR_READY' || candidate.queueStatus === 'CLAIMED') {
        statusMsg = 'Doctor is ready — Join your consultation now!';
        imminent = true;
      } else if (candidate.earlyInvitationStatus === 'PENDING') {
        statusMsg = 'Your doctor offered an earlier consultation! Open My Consultations to accept.';
        imminent = true;
      } else if (candidate.queueStatus === 'WAITING') {
        statusMsg = 'You are checked in and waiting in the queue for your doctor.';
        imminent = false;
      } else if ((candidate.queueStatus === 'CHECK_IN_OPEN' || candidate.eligibleForWaitingRoom) && !candidate.checkedInAt) {
        statusMsg = diffMinutes > 0
          ? `Starts in ${diffMinutes} minute${diffMinutes === 1 ? '' : 's'} — Queue check-in is open!`
          : 'Window is active — Check in to join the waiting queue!';
        imminent = true;
      } else if (diffMinutes > 15) {
        statusMsg = `Starts in ${diffMinutes} minutes · Queue check-in opens 15 mins before`;
        imminent = false;
      } else if (diffMinutes > 1) {
        statusMsg = `Starts in ${diffMinutes} minutes`;
      } else if (diffMinutes > 0) {
        statusMsg = 'Starts in 1 minute';
        imminent = true;
      } else {
        statusMsg = 'Consultation window is active — Join now!';
        imminent = true;
      }

      setTimeStatus(statusMsg);
      setIsImminent(imminent);
      setActiveAppointment(candidate);

      // Play audio chime and push notification once when imminent
      if (imminent && !chimePlayedRef.current.has(candidate.id)) {
        chimePlayedRef.current.add(candidate.id);
        playNotificationChime();
        triggerDesktopNotification(candidate, statusMsg);
      }
    } catch (err) {
      // Silently fail polling
    }
  }, [currentUser, triggerDesktopNotification]);

  useEffect(() => {
    checkUpcomingAppointments();
    const interval = setInterval(checkUpcomingAppointments, 10000); // Check every 10s
    const onFocus = () => checkUpcomingAppointments();
    window.addEventListener('focus', onFocus);
    return () => {
      clearInterval(interval);
      window.removeEventListener('focus', onFocus);
    };
  }, [checkUpcomingAppointments]);

  // Don't show banner if already inside the consultation room or if dismissed
  const isConsultationRoom = location.pathname.startsWith('/consultation');
  if (isConsultationRoom || !activeAppointment || dismissedApptId === activeAppointment.id) {
    return null;
  }

  const partnerLabel = currentUser?.role === 'DOCTOR' ? 'Patient' : 'Doctor';
  const partnerName = currentUser?.role === 'DOCTOR'
    ? (activeAppointment.patientName || 'Patient')
    : (activeAppointment.doctorName ? `Dr. ${activeAppointment.doctorName}` : 'Doctor');

  return (
    <div
      style={{
        position: 'sticky',
        top: 0,
        zIndex: 9999,
        background: isImminent
          ? 'linear-gradient(90deg, #047857 0%, #0d9488 50%, #0284c7 100%)'
          : 'linear-gradient(90deg, #065f46 0%, #047857 100%)',
        color: '#ffffff',
        padding: '10px 20px',
        boxShadow: '0 4px 20px rgba(4, 120, 87, 0.35)',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
        flexWrap: 'wrap',
        gap: '12px',
        animation: 'slideDown 0.35s ease-out',
        borderBottom: '1px solid rgba(255, 255, 255, 0.2)',
      }}
    >
      <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
        <div
          style={{
            width: '36px',
            height: '36px',
            borderRadius: '50%',
            backgroundColor: 'rgba(255, 255, 255, 0.2)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            animation: isImminent ? 'pulse 1.5s infinite' : 'none',
          }}
        >
          {isImminent ? <Bell size={18} color="#fff" /> : <Clock size={18} color="#fff" />}
        </div>
        <div>
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
            <span
              style={{
                fontSize: '11px',
                fontWeight: 800,
                letterSpacing: '0.06em',
                textTransform: 'uppercase',
                backgroundColor: 'rgba(255, 255, 255, 0.25)',
                padding: '2px 8px',
                borderRadius: '6px',
              }}
            >
              {activeAppointment.consultationType === 'VIDEO' ? 'Video Consultation' : 'In-Person Consultation'}
            </span>
            <span style={{ fontSize: '13px', fontWeight: 600 }}>
              {partnerLabel}: <strong>{partnerName}</strong>
            </span>
          </div>
          <p style={{ margin: '2px 0 0', fontSize: '13px', opacity: 0.95, fontWeight: 500 }}>
            {timeStatus}
          </p>
        </div>
      </div>

      <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
        {currentUser?.role === 'PATIENT' &&
          (activeAppointment.queueStatus === 'CHECK_IN_OPEN' || activeAppointment.eligibleForWaitingRoom) &&
          !activeAppointment.checkedInAt && (
            <button
              onClick={async () => {
                requestNotificationPermission();
                try {
                  await appointmentsApi.checkIn(activeAppointment.id);
                  await checkUpcomingAppointments();
                } catch {
                  navigate('/appointments');
                }
              }}
              style={{
                display: 'inline-flex',
                alignItems: 'center',
                gap: '6px',
                backgroundColor: '#fef08a',
                color: '#064e3b',
                border: 'none',
                borderRadius: '9999px',
                padding: '8px 16px',
                fontSize: '13px',
                fontWeight: 700,
                cursor: 'pointer',
                boxShadow: '0 2px 10px rgba(0,0,0,0.15)',
              }}
            >
              <Clock size={15} />
              <span>Check In to Queue</span>
            </button>
          )}
        <button
          onClick={() => {
            requestNotificationPermission();
            if (activeAppointment.consultationType === 'VIDEO') {
              navigate(`/consultation/${activeAppointment.id}`);
            } else {
              navigate('/appointments');
            }
          }}
          style={{
            display: 'inline-flex',
            alignItems: 'center',
            gap: '8px',
            backgroundColor: '#ffffff',
            color: '#047857',
            border: 'none',
            borderRadius: '9999px',
            padding: '8px 18px',
            fontSize: '13px',
            fontWeight: 700,
            cursor: 'pointer',
            boxShadow: '0 2px 10px rgba(0,0,0,0.15)',
            transition: 'transform 0.15s ease, box-shadow 0.15s ease',
          }}
          onMouseEnter={e => {
            e.currentTarget.style.transform = 'scale(1.04)';
          }}
          onMouseLeave={e => {
            e.currentTarget.style.transform = 'scale(1)';
          }}
        >
          {activeAppointment.consultationType === 'VIDEO' ? <Video size={16} /> : <Clock size={16} />}
          <span>{activeAppointment.consultationType === 'VIDEO' ? 'Join Video Call' : 'View Appointment'}</span>
          <ArrowRight size={14} />
        </button>

        <button
          onClick={() => setDismissedApptId(activeAppointment.id)}
          title="Dismiss reminder"
          style={{
            background: 'transparent',
            border: 'none',
            color: 'rgba(255, 255, 255, 0.8)',
            cursor: 'pointer',
            padding: '6px',
            borderRadius: '50%',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
          }}
        >
          <X size={18} />
        </button>
      </div>
    </div>
  );
};

