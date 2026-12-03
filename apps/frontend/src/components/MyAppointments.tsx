import React, { useCallback, useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { AnimatePresence, motion } from 'framer-motion';
import { PageTransition } from '../motion/PageTransition';
import { listItem } from '../motion/presets';
import { Calendar, Clock, Loader2, MapPin, Video, FileText, XCircle, Star, AlertCircle } from 'lucide-react';
import type { Appointment } from '../types';
import { appointmentsApi, earlyInvitationsApi } from '../services/api';
import { DoctorReviewModal } from './DoctorReviewModal';
import { CancelRefundModal } from './CancelRefundModal';
import { MeetingSummaryModal } from './MeetingSummaryModal';
import {
  isAppointmentExpired,
  formatAppointmentSlot,
  getAppointmentStatusDetails,
} from '../utils/appointmentStatus';
import { getDoctorInitials } from '../utils/doctorInitials';

type Tab = 'upcoming' | 'past' | 'cancelled';

function tabFor(a: Appointment): Tab {
  if (a.status === 'CANCELLED') return 'cancelled';
  if (a.status === 'COMPLETED' || a.status === 'NO_SHOW' || isAppointmentExpired(a.slotAt, a.status)) return 'past';
  return 'upcoming';
}

function formatSlot(iso?: string): string {
  return formatAppointmentSlot(iso);
}

function formatTimeOnly(iso?: string): string {
  if (!iso) return '';
  const d = new Date(iso);
  if (isNaN(d.getTime())) return '';
  return d.toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' });
}

function getCheckInOpenTimeIso(appt: Appointment): string | undefined {
  if (appt.checkInOpenAt) return appt.checkInOpenAt;
  const anchor = appt.windowStart || appt.slotAt;
  if (!anchor) return undefined;
  const t = new Date(anchor).getTime();
  if (isNaN(t)) return undefined;
  return new Date(t - 15 * 60 * 1000).toISOString();
}

function queueBadgeLabel(queueStatus?: Appointment['queueStatus']): string | null {
  switch (queueStatus) {
    case 'SCHEDULED':
      return 'Queue: Scheduled';
    case 'CHECK_IN_OPEN':
      return 'Queue: Check-in Open';
    case 'WAITING':
      return 'In Waiting Queue';
    case 'CLAIMED':
    case 'DOCTOR_READY':
      return 'Doctor Ready';
    case 'IN_PROGRESS':
      return 'In Consultation';
    default:
      return null;
  }
}

function urgencyColor(u: Appointment['urgency']): string {
  if (u === 'EMERGENCY') return '#dc2626';
  if (u === 'URGENT') return '#d97706';
  return '#059669';
}

function urgencyBg(u: Appointment['urgency']): string {
  if (u === 'EMERGENCY') return 'rgba(220, 38, 38, 0.08)';
  if (u === 'URGENT') return 'rgba(217, 119, 6, 0.1)';
  return 'rgba(5, 150, 105, 0.08)';
}

export const MyAppointments: React.FC = () => {
  const navigate = useNavigate();
  const [tab, setTab] = useState<Tab>('upcoming');
  const [appointments, setAppointments] = useState<Appointment[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [reviewingAppt, setReviewingAppt] = useState<Appointment | null>(null);
  const [cancelModalAppt, setCancelModalAppt] = useState<Appointment | null>(null);
  const [summaryAppt, setSummaryAppt] = useState<Appointment | null>(null);
  const [pendingInvitesByAppt, setPendingInvitesByAppt] = useState<Record<string, string>>({});
  const [busyActionId, setBusyActionId] = useState<string | null>(null);
  const [actionBanner, setActionBanner] = useState<string | null>(null);

  const reload = useCallback(() => {
    setLoading(true);
    setError(null);
    Promise.all([
      appointmentsApi.mine(),
      earlyInvitationsApi.mine().catch(() => []),
    ])
      .then(([appts, invites]) => {
        setAppointments(appts);
        const map: Record<string, string> = {};
        for (const inv of invites || []) {
          if (inv.status === 'PENDING' && inv.appointmentId) {
            map[inv.appointmentId] = inv.id;
          }
        }
        setPendingInvitesByAppt(map);
      })
      .catch(err => setError(err.message || 'Failed to load appointments'))
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    reload();
    const interval = window.setInterval(reload, 15000);
    return () => window.clearInterval(interval);
  }, [reload]);

  const showBanner = (msg: string) => {
    setActionBanner(msg);
    window.setTimeout(() => setActionBanner(prev => (prev === msg ? null : prev)), 4000);
  };

  const handleCheckIn = async (appointmentId: string) => {
    setBusyActionId(appointmentId);
    try {
      const res = await appointmentsApi.checkIn(appointmentId);
      showBanner(res.message || 'Checked in! You are now in the waiting queue.');
      reload();
    } catch (err: any) {
      showBanner(err?.message || 'Could not check in right now.');
    } finally {
      setBusyActionId(null);
    }
  };

  const handleJoinConsultation = async (appt: Appointment) => {
    const isDoctorReady = appt.queueStatus === 'DOCTOR_READY' || appt.queueStatus === 'CLAIMED' || appt.queueStatus === 'IN_PROGRESS';
    const isWaiting = appt.queueStatus === 'WAITING';
    const isCheckInOpen = Boolean(appt.eligibleForWaitingRoom || appt.queueStatus === 'CHECK_IN_OPEN');

    if (isDoctorReady) {
      if (appt.consultationType === 'VIDEO') {
        navigate(`/consultation/${appt.id}`);
      } else {
        showBanner('Your doctor is ready for your in-person consultation!');
      }
      return;
    }

    if (isWaiting) {
      showBanner('You are in the waiting queue. Please wait for your doctor to call you.');
      return;
    }

    if (isCheckInOpen) {
      await handleCheckIn(appt.id);
      return;
    }

    const openIso = getCheckInOpenTimeIso(appt);
    showBanner(
      openIso
        ? `Queue check-in opens 15 minutes before your window (at ${formatSlot(openIso)}). Please wait until then or wait for an early invitation from your doctor.`
        : 'Queue check-in is not open yet. It opens 15 minutes before your appointment window.'
    );
  };

  const handleRespondEarlyInvite = async (inviteId: string, accept: boolean) => {
    setBusyActionId(inviteId);
    try {
      await (accept ? earlyInvitationsApi.accept(inviteId) : earlyInvitationsApi.decline(inviteId));
      showBanner(
        accept
          ? 'Earlier consultation accepted! You are now in the waiting queue.'
          : 'Original appointment window preserved.'
      );
      reload();
    } catch (err: any) {
      showBanner(err?.message || 'Could not respond to invitation.');
    } finally {
      setBusyActionId(null);
    }
  };

  const filtered = appointments.filter(a => tabFor(a) === tab);
  const counts = {
    upcoming: appointments.filter(a => tabFor(a) === 'upcoming').length,
    past: appointments.filter(a => tabFor(a) === 'past').length,
    cancelled: appointments.filter(a => tabFor(a) === 'cancelled').length,
  };

  return (
    <PageTransition style={{ width: '100%', maxWidth: '1440px', margin: '48px auto', padding: '0 24px', boxSizing: 'border-box' }}>
      <div style={{
        display: 'flex', alignItems: 'center', justifyContent: 'space-between',
        flexWrap: 'wrap', gap: '20px', marginBottom: '28px',
      }}>
        <div>
          <h1 style={{ fontSize: '30px', fontWeight: 700, color: '#0b3f3a', letterSpacing: '-0.02em', margin: 0 }}>
            My Consultations
          </h1>
          <p style={{ color: '#52736d', margin: '6px 0 0 0' }}>
            Track your booked, past, and cancelled visits.
          </p>
        </div>
        <button onClick={() => navigate('/book')} className="btn btn-primary hover-lift">
          <Calendar size={16} /> Book New Consultation
        </button>
      </div>

      {actionBanner && (
        <div style={{
          marginBottom: '20px', padding: '12px 16px', borderRadius: '12px',
          backgroundColor: '#ecfdf5', border: '1px solid rgba(15, 23, 42, 0.09)', color: '#065f46',
          fontSize: '13.5px', fontWeight: 600, display: 'flex', justifyContent: 'space-between', alignItems: 'center',
        }}>
          <span>{actionBanner}</span>
          <button onClick={() => setActionBanner(null)} style={{ background: 'none', border: 'none', cursor: 'pointer', color: '#065f46', fontWeight: 700 }}>✕</button>
        </div>
      )}

      <div style={{
        display: 'flex', gap: '8px', marginBottom: '24px',
        borderBottom: '1px solid rgba(15, 23, 42, 0.09)', paddingBottom: '2px',
      }}>
        {([
          { k: 'upcoming', label: `Upcoming (${counts.upcoming})` },
          { k: 'past', label: `Past (${counts.past})` },
          { k: 'cancelled', label: `Cancelled (${counts.cancelled})` },
        ] as const).map(t => {
          const active = tab === t.k;
          return (
            <button
              key={t.k}
              onClick={() => setTab(t.k)}
              style={{
                padding: '10px 18px', fontSize: '14px',
                fontWeight: active ? 700 : 500,
                color: active ? '#0b3f3a' : '#52736d',
                background: 'transparent', border: 'none',
                borderBottom: active ? '2px solid #0f766e' : '2px solid transparent',
                cursor: 'pointer', marginBottom: '-2px',
              }}
            >
              {t.label}
            </button>
          );
        })}
      </div>

      {loading && (
        <div style={{ padding: '48px', textAlign: 'center', color: '#52736d' }}>
          <Loader2 size={24} className="animate-spin" style={{ display: 'inline', marginRight: 8 }} />
          Loading…
        </div>
      )}

      {error && (
        <div style={{
          padding: '14px 18px', borderRadius: '12px',
          backgroundColor: 'rgba(220, 38, 38, 0.08)',
          border: '1px solid rgba(220, 38, 38, 0.25)',
          color: '#dc2626', fontSize: '14px',
        }}>
          {error}
        </div>
      )}

      {!loading && !error && filtered.length === 0 && (
        <div className="card card-hover" style={{ padding: '48px', textAlign: 'center' }}>
          <div style={{
            width: '56px', height: '56px', borderRadius: '50%',
            backgroundColor: '#eaf6f2', color: '#0f766e',
            display: 'flex', alignItems: 'center', justifyContent: 'center',
            margin: '0 auto 16px',
          }}>
            <Calendar size={26} />
          </div>
          <h2 style={{ fontSize: '18px', fontWeight: 700, color: '#0b3f3a', marginBottom: '8px' }}>
            Nothing in {tab}
          </h2>
          <p style={{ color: '#52736d', marginBottom: '24px' }}>
            {tab === 'upcoming'
              ? 'Book a consultation to populate this list.'
              : 'Your history will appear here as you use PulseCare.'}
          </p>
          {tab === 'upcoming' && (
            <button onClick={() => navigate('/book')} className="btn btn-primary hover-lift">
              Start Triage & Booking
            </button>
          )}
        </div>
      )}

      {!loading && !error && filtered.length > 0 && (
        <div style={{
          display: 'grid',
          gap: '20px',
          gridTemplateColumns: 'repeat(auto-fill, minmax(360px, 1fr))',
          width: '100%',
        }}>
          <AnimatePresence>
            {filtered.map(appt => {
              const details = getAppointmentStatusDetails(appt);
              const canCancel = details.canCancel;
              return (
                <motion.div
                  key={appt.id}
                  layout
                  variants={listItem}
                  initial="initial"
                  animate="animate"
                  exit="exit"
                  className="card card-hover"
                  style={{
                    padding: '24px',
                    display: 'flex',
                    flexDirection: 'column',
                    justifyContent: 'space-between',
                    height: '100%',
                    boxSizing: 'border-box',
                  }}
                >
                  <div>
                    <div style={{
                      display: 'flex', alignItems: 'center', justifyContent: 'space-between',
                      flexWrap: 'wrap', gap: '12px',
                      borderBottom: '1px solid rgba(15, 23, 42, 0.09)',
                      paddingBottom: '16px', marginBottom: '16px',
                    }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: '14px' }}>
                        {appt.doctorAvatarUrl ? (
                          <img
                            src={appt.doctorAvatarUrl}
                            alt={appt.doctorName ?? ''}
                            style={{ width: '48px', height: '48px', borderRadius: '50%', objectFit: 'cover' }}
                          />
                        ) : (
                          <div style={{
                            width: '48px', height: '48px', borderRadius: '50%',
                            backgroundColor: '#eaf6f2', color: '#0f766e',
                            display: 'flex', alignItems: 'center', justifyContent: 'center',
                            fontWeight: 700,
                          }}>
                            {getDoctorInitials(appt.doctorName)}
                          </div>
                        )}
                        <div>
                          <h2 style={{ fontSize: '17px', fontWeight: 700, color: '#0b3f3a', margin: 0 }}>
                            {appt.doctorName ?? 'Attending physician'}
                          </h2>
                          <div style={{ fontSize: '13px', color: '#52736d' }}>
                            {appt.doctorSpecialty}{appt.doctorHospital ? ` · ${appt.doctorHospital}` : ''}
                          </div>
                        </div>
                      </div>
                      <div style={{ display: 'flex', alignItems: 'center', gap: '8px', flexWrap: 'wrap' }}>
                        <span
                          className="badge-morph"
                          style={{
                            padding: '3px 10px', borderRadius: '9999px',
                            fontSize: '12px', fontWeight: 700,
                            color: urgencyColor(appt.urgency), backgroundColor: urgencyBg(appt.urgency),
                          }}
                        >{appt.urgency}</span>
                        {!details.isPast && details.key !== 'CANCELLED' && queueBadgeLabel(appt.queueStatus) && (
                          <span
                            style={{
                              padding: '3px 10px',
                              borderRadius: '9999px',
                              fontSize: '12px',
                              fontWeight: 600,
                              color: appt.queueStatus === 'WAITING' || appt.queueStatus === 'DOCTOR_READY' || appt.queueStatus === 'CLAIMED' ? '#0f766e' : '#475569',
                              backgroundColor: appt.queueStatus === 'WAITING' || appt.queueStatus === 'DOCTOR_READY' || appt.queueStatus === 'CLAIMED' ? '#ccfbf1' : '#f1f5f9',
                              border: '1px solid rgba(15, 23, 42, 0.09)',
                            }}
                          >
                            {queueBadgeLabel(appt.queueStatus)}
                          </span>
                        )}
                        <span
                          className="badge-morph"
                          style={{
                            padding: '3px 10px', borderRadius: '9999px',
                            fontSize: '12px', fontWeight: 600,
                            color: details.badgeColor, backgroundColor: details.badgeBg,
                            border: `1px solid ${details.badgeBorder}`,
                            display: 'inline-flex', alignItems: 'center', gap: '5px',
                          }}
                        >
                          {details.key === 'LIVE_NOW' && (
                            <span style={{ width: 6, height: 6, borderRadius: '50%', backgroundColor: '#10b981', display: 'inline-block' }} />
                          )}
                          {details.label}
                        </span>
                      </div>
                    </div>

                    <div style={{
                      display: 'grid',
                      gridTemplateColumns: 'repeat(auto-fit, minmax(130px, 1fr))',
                      gap: '12px',
                      backgroundColor: '#eaf6f2',
                      padding: '14px 18px', borderRadius: '12px',
                      marginBottom: '14px', fontSize: '13px',
                      border: '1px solid rgba(15, 23, 42, 0.09)',
                    }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                        <Clock size={16} color="#0f766e" />
                        <span>
                          <strong>Appointment window:</strong>{' '}
                          {appt.windowStart
                            ? `${formatSlot(appt.windowStart)}${appt.windowEnd ? `–${formatTimeOnly(appt.windowEnd)}` : ''}`
                            : formatSlot(appt.slotAt)}
                        </span>
                      </div>
                      <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                        {appt.consultationType === 'VIDEO' ? (
                          <Video size={16} color="#0f766e" />
                        ) : (
                          <MapPin size={16} color="#0f766e" />
                        )}
                        <span><strong>Mode:</strong> {appt.consultationType === 'VIDEO' ? 'Telehealth' : 'In-Person'}</span>
                      </div>
                      <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                        <FileText size={16} color="#0f766e" />
                        <span><strong>Ref:</strong> {appt.id.slice(0, 8)}</span>
                      </div>
                    </div>

                    {!details.isPast && details.key !== 'CANCELLED' && (!appt.queueStatus || appt.queueStatus === 'SCHEDULED') && !appt.eligibleForWaitingRoom && !appt.checkedInAt && (
                      <div style={{ padding: '10px 14px', marginBottom: 12, borderRadius: '10px', border: '1px solid #cbd5e1', background: '#f8fafc', color: '#334155', fontSize: 13 }}>
                        <strong>Waiting queue:</strong> Check-in opens 15 minutes before your window
                        {getCheckInOpenTimeIso(appt) ? ` (at ${formatSlot(getCheckInOpenTimeIso(appt))})` : ''}.
                      </div>
                    )}
                    {!details.isPast && details.key !== 'CANCELLED' && (appt.eligibleForWaitingRoom || appt.queueStatus === 'CHECK_IN_OPEN') && !appt.checkedInAt && (
                      <div style={{ padding: '10px 14px', marginBottom: 12, borderRadius: '10px', border: '1px solid rgba(15, 23, 42, 0.09)', background: '#f0fdfa', color: '#0f766e', fontSize: 13, fontWeight: 500 }}>
                        Check-in is open! Click <strong>Check in</strong> below to join the doctor&apos;s waiting queue.
                      </div>
                    )}
                    {appt.queueStatus === 'WAITING' && (
                      <div style={{ padding: '10px 14px', marginBottom: 12, borderRadius: '10px', border: '1px solid rgba(15, 23, 42, 0.09)', background: '#f0fdfa', color: '#115e59', fontSize: 13 }}>
                        You are checked in and in the waiting queue for the doctor.
                      </div>
                    )}
                    {(appt.queueStatus === 'DOCTOR_READY' || appt.queueStatus === 'CLAIMED') && (
                      <div style={{ padding: '10px 14px', marginBottom: 12, borderRadius: '10px', border: '1px solid rgba(15, 23, 42, 0.09)', background: '#f0fdf4', color: '#166534', fontSize: 13, fontWeight: 600 }}>
                        Your doctor is ready. Join the consultation now.
                      </div>
                    )}
                    {!details.isPast && details.key !== 'CANCELLED' && appt.earlyInvitationStatus === 'PENDING' && (() => {
                      const inviteId = appt.pendingInvitationId || pendingInvitesByAppt[appt.id];
                      if (!inviteId) return null;
                      const busy = busyActionId === inviteId;
                      return (
                        <div style={{ padding: '12px 14px', marginBottom: 12, borderRadius: '10px', border: '1px solid #fbbf24', background: '#fffbeb', color: '#78350f', fontSize: 13 }}>
                          <div style={{ fontWeight: 700, marginBottom: '4px' }}>Earlier Consultation Offer</div>
                          <div style={{ marginBottom: '10px', lineHeight: 1.45 }}>
                            Your doctor has offered an earlier consultation. Accept to open queue check-in now, or decline to keep your original window.
                          </div>
                          <div style={{ display: 'flex', gap: '8px', flexWrap: 'wrap' }}>
                            <button
                              onClick={() => handleRespondEarlyInvite(inviteId, true)}
                              disabled={busy}
                              className="btn btn-primary"
                              style={{ padding: '6px 12px', fontSize: '12.5px' }}
                            >
                              {busy ? 'Processing…' : 'Accept & Join Queue'}
                            </button>
                            <button
                              onClick={() => handleRespondEarlyInvite(inviteId, false)}
                              disabled={busy}
                              className="btn btn-secondary"
                              style={{ padding: '6px 12px', fontSize: '12.5px' }}
                            >
                              Keep Original Window
                            </button>
                          </div>
                        </div>
                      );
                    })()}

                    {details.key === 'EXPIRED' && (
                      <div style={{
                        padding: '10px 14px', borderRadius: '10px',
                        backgroundColor: '#fef2f2', border: '1px solid #fee2e2',
                        fontSize: '12.5px', color: '#991b1b', marginBottom: '14px',
                        display: 'flex', alignItems: 'center', gap: '8px',
                      }}>
                        <AlertCircle size={15} style={{ flexShrink: 0 }} />
                        <span><strong>Consultation Expired:</strong> Scheduled slot elapsed without attendance. Consultation room is closed.</span>
                      </div>
                    )}

                    {appt.chiefComplaint && (
                      <div style={{ fontSize: '14px', marginBottom: '12px', color: '#0b3f3a' }}>
                        <strong>Reported concern:</strong> {appt.chiefComplaint}
                      </div>
                    )}
                  </div>

                  <div style={{ display: 'flex', gap: '10px', flexWrap: 'wrap', marginTop: 'auto', paddingTop: '16px' }}>
                    {!details.isPast && details.key !== 'CANCELLED' && (
                      <button
                        onClick={() => handleJoinConsultation(appt)}
                        disabled={busyActionId === appt.id}
                        className="btn btn-primary hover-lift"
                        style={{
                          backgroundColor:
                            appt.queueStatus === 'DOCTOR_READY' || appt.queueStatus === 'CLAIMED'
                              ? '#10b981'
                              : appt.eligibleForWaitingRoom || appt.queueStatus === 'CHECK_IN_OPEN' || appt.queueStatus === 'WAITING'
                              ? '#0f766e'
                              : '#475569',
                          borderColor: 'transparent',
                          display: 'inline-flex',
                          alignItems: 'center',
                          gap: '6px',
                        }}
                      >
                        {appt.consultationType === 'VIDEO' ? <Video size={14} /> : <Clock size={14} />}
                        {busyActionId === appt.id
                          ? 'Joining Queue…'
                          : appt.queueStatus === 'DOCTOR_READY' || appt.queueStatus === 'CLAIMED'
                          ? 'Join Consultation'
                          : appt.queueStatus === 'WAITING'
                          ? 'In Queue (Waiting)'
                          : appt.eligibleForWaitingRoom || appt.queueStatus === 'CHECK_IN_OPEN'
                          ? 'Join Queue'
                          : 'Join Consultation'}
                      </button>
                    )}
                    {details.key === 'COMPLETED' && appt.consultationType === 'VIDEO' && (
                      <button
                        onClick={() => setSummaryAppt(appt)}
                        className="btn btn-secondary hover-lift"
                        style={{ display: 'inline-flex', alignItems: 'center', gap: '6px' }}
                      >
                        <FileText size={14} /> Meeting Summary
                      </button>
                    )}
                    {(details.key === 'EXPIRED' || details.key === 'CANCELLED') && (
                      <button
                        onClick={() => navigate('/book')}
                        className="btn btn-primary hover-lift"
                        style={{ display: 'inline-flex', alignItems: 'center', gap: '6px' }}
                      >
                        <Calendar size={14} /> Book Again
                      </button>
                    )}
                    <button
                      onClick={() => navigate(`/appointments/${appt.id}`)}
                      className="btn btn-secondary hover-lift"
                    >
                      View details
                    </button>
                    {appt.status === 'COMPLETED' && (
                      <button
                        onClick={() => setReviewingAppt(appt)}
                        className="btn btn-secondary hover-lift"
                        style={{
                          display: 'inline-flex',
                          alignItems: 'center',
                          gap: '6px',
                          color: '#b45309',
                          borderColor: 'rgba(217, 119, 6, 0.35)',
                          backgroundColor: 'rgba(254, 243, 199, 0.4)',
                        }}
                      >
                        <Star size={14} fill="#f59e0b" color="#d97706" /> Rate Doctor
                      </button>
                    )}
                    {canCancel && (
                      <button
                        onClick={() => setCancelModalAppt(appt)}
                        className="btn btn-secondary hover-lift"
                        style={{
                          color: '#dc2626',
                          borderColor: 'rgba(220,38,38,0.3)',
                          display: 'inline-flex',
                          alignItems: 'center',
                          gap: '6px',
                        }}
                      >
                        <XCircle size={14} /> Cancel & Refund
                      </button>
                    )}
                  </div>
                </motion.div>
              );
            })}
          </AnimatePresence>
        </div>
      )}

      {/* Cancellation & Tiered Refund Modal */}
      {cancelModalAppt && (
        <CancelRefundModal
          isOpen={!!cancelModalAppt}
          appointmentId={cancelModalAppt.id}
          doctorName={cancelModalAppt.doctorName}
          slotTimeStr={formatSlot(cancelModalAppt.slotAt)}
          onClose={() => setCancelModalAppt(null)}
          onSuccess={() => {
            reload();
          }}
        />
      )}

      {/* Post-appointment Review Modal */}
      {reviewingAppt && (
        <DoctorReviewModal
          isOpen={!!reviewingAppt}
          onClose={() => setReviewingAppt(null)}
          appointmentId={reviewingAppt.id}
          doctorId={reviewingAppt.doctorId}
          doctorName={reviewingAppt.doctorName}
          doctorSpecialty={reviewingAppt.doctorSpecialty}
          doctorAvatarUrl={reviewingAppt.doctorAvatarUrl}
          onSuccess={() => reload()}
        />
      )}
      {/* Meeting Summary Modal */}
      {summaryAppt && (
        <MeetingSummaryModal
          appointment={summaryAppt}
          onClose={() => setSummaryAppt(null)}
        />
      )}
    </PageTransition>
  );
};
