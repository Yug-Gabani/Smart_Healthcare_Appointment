import React, { useCallback, useEffect, useMemo, useState } from 'react';
import { Navigate } from 'react-router-dom';
import {
  AlertCircle,
  CalendarClock,
  CheckCircle2,
  Download,
  FileText,
  Loader2,
  PenLine,
  Pill,
  RefreshCw,
  Search,
} from 'lucide-react';
import { PageTransition } from '../motion/PageTransition';
import type { Appointment, DoctorStatus, Prescription, PrescriptionStatus } from '../types';
import { describePrescriptionItem } from '../types';
import { appointmentsApi, doctorProfileApi, prescriptionsApi } from '../services/api';
import { downloadPdfBlob } from '../utils/pharmacyCartUtils';
import { PrescriptionEditor } from './PrescriptionEditor';

type RxFilter = 'ALL' | PrescriptionStatus | 'NEEDS_RX';

function formatDate(iso?: string): string {
  if (!iso) return '—';
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return '—';
  return d.toLocaleString(undefined, {
    weekday: 'short',
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  });
}

function statusPillStyle(status: PrescriptionStatus): { bg: string; color: string; label: string } {
  switch (status) {
    case 'SIGNED':
      return { bg: '#ecfdf5', color: '#059669', label: 'Signed' };
    case 'DRAFT':
      return { bg: '#fef3c7', color: '#b45309', label: 'Draft' };
    case 'VOIDED':
      return { bg: '#fee2e2', color: '#b91c1c', label: 'Voided' };
  }
}

export const DoctorPrescriptionsPage: React.FC = () => {
  const [verifiedStatus, setVerifiedStatus] = useState<DoctorStatus | null>(null);
  const [statusChecked, setStatusChecked] = useState(false);

  const [appointments, setAppointments] = useState<Appointment[]>([]);
  const [rxByAppt, setRxByAppt] = useState<Record<string, Prescription[]>>({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const [filter, setFilter] = useState<RxFilter>('ALL');
  const [searchQuery, setSearchQuery] = useState('');
  const [editorTarget, setEditorTarget] = useState<Appointment | null>(null);
  const [pdfBusyId, setPdfBusyId] = useState<string | null>(null);

  const fetchAll = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const [active, past] = await Promise.all([
        appointmentsApi.doctorQueue('active'),
        appointmentsApi.doctorQueue('past'),
      ]);

      const mergedMap = new Map<string, Appointment>();
      for (const a of [...active, ...past]) {
        if (!mergedMap.has(a.id)) mergedMap.set(a.id, a);
      }

      const eligible = Array.from(mergedMap.values())
        .filter(a => a.status !== 'CANCELLED' && a.status !== 'NO_SHOW' && a.status !== 'EXPIRED')
        .sort((a, b) => new Date(b.slotAt || b.createdAt).getTime() - new Date(a.slotAt || a.createdAt).getTime());

      setAppointments(eligible);

      const results = await Promise.allSettled(
        eligible.map(async a => ({
          apptId: a.id,
          items: await prescriptionsApi.listForAppointment(a.id),
        }))
      );

      const nextMap: Record<string, Prescription[]> = {};
      for (const res of results) {
        if (res.status === 'fulfilled') {
          nextMap[res.value.apptId] = res.value.items;
        }
      }
      setRxByAppt(nextMap);
    } catch (err: any) {
      setError(err?.message || 'Could not load doctor prescriptions.');
    } finally {
      setLoading(false);
    }
  }, []);

  const refreshAppointmentRx = useCallback(async (appointmentId: string) => {
    try {
      const items = await prescriptionsApi.listForAppointment(appointmentId);
      setRxByAppt(prev => ({ ...prev, [appointmentId]: items }));
    } catch {
      /* ignore silent single-row refresh error */
    }
  }, []);

  useEffect(() => {
    let mounted = true;
    doctorProfileApi
      .me()
      .then(d => {
        if (mounted) setVerifiedStatus(d.status);
      })
      .catch(() => {
        if (mounted) setVerifiedStatus('APPROVED');
      })
      .finally(() => {
        if (mounted) setStatusChecked(true);
      });
    return () => {
      mounted = false;
    };
  }, []);

  useEffect(() => {
    if (statusChecked && (!verifiedStatus || verifiedStatus === 'APPROVED')) {
      void fetchAll();
    }
  }, [statusChecked, verifiedStatus, fetchAll]);

  const apptById = useMemo(() => {
    const map = new Map<string, Appointment>();
    for (const a of appointments) map.set(a.id, a);
    return map;
  }, [appointments]);

  const allPrescriptions = useMemo(() => {
    const list: { rx: Prescription; appt?: Appointment }[] = [];
    for (const appt of appointments) {
      for (const rx of rxByAppt[appt.id] ?? []) {
        list.push({ rx, appt });
      }
    }
    list.sort(
      (a, b) =>
        new Date(b.rx.signedAt || b.rx.updatedAt || b.rx.createdAt).getTime() -
        new Date(a.rx.signedAt || a.rx.updatedAt || a.rx.createdAt).getTime()
    );
    return list;
  }, [appointments, rxByAppt]);

  const needsRxAppointments = useMemo(
    () =>
      appointments.filter(a => {
        const list = rxByAppt[a.id] ?? [];
        const hasActiveRx = list.some(r => r.status === 'SIGNED' || r.status === 'DRAFT');
        return !hasActiveRx && (a.status === 'COMPLETED' || a.status === 'CONFIRMED' || a.status === 'BOOKED');
      }),
    [appointments, rxByAppt]
  );

  const counts = useMemo(() => {
    let signed = 0;
    let draft = 0;
    let voided = 0;
    for (const { rx } of allPrescriptions) {
      if (rx.status === 'SIGNED') signed += 1;
      else if (rx.status === 'DRAFT') draft += 1;
      else if (rx.status === 'VOIDED') voided += 1;
    }
    return {
      total: allPrescriptions.length,
      signed,
      draft,
      voided,
      needsRx: needsRxAppointments.length,
    };
  }, [allPrescriptions, needsRxAppointments]);

  const queryNorm = searchQuery.trim().toLowerCase();

  const visiblePrescriptions = useMemo(() => {
    if (filter === 'NEEDS_RX') return [];
    return allPrescriptions.filter(({ rx, appt }) => {
      if (filter !== 'ALL' && rx.status !== filter) return false;
      if (!queryNorm) return true;
      const patient = (rx.patientName || appt?.patientName || '').toLowerCase();
      const complaint = (appt?.chiefComplaint || '').toLowerCase();
      const meds = rx.items.map(i => i.drugName.toLowerCase()).join(' ');
      const notes = (rx.notes || '').toLowerCase();
      return (
        patient.includes(queryNorm) ||
        complaint.includes(queryNorm) ||
        meds.includes(queryNorm) ||
        notes.includes(queryNorm)
      );
    });
  }, [allPrescriptions, filter, queryNorm]);

  const visibleNeedsRx = useMemo(() => {
    if (filter !== 'NEEDS_RX' && filter !== 'ALL') return [];
    return needsRxAppointments.filter(a => {
      if (!queryNorm) return true;
      const patient = (a.patientName || '').toLowerCase();
      const complaint = (a.chiefComplaint || '').toLowerCase();
      return patient.includes(queryNorm) || complaint.includes(queryNorm);
    });
  }, [needsRxAppointments, filter, queryNorm]);

  const handleDownloadPdf = async (rx: Prescription) => {
    setPdfBusyId(rx.id);
    try {
      await downloadPdfBlob(prescriptionsApi.pdfUrl(rx.id), `prescription-${rx.id.slice(0, 8)}.pdf`);
    } catch (err: any) {
      setError(err?.message || 'Unable to download prescription PDF.');
    } finally {
      setPdfBusyId(null);
    }
  };

  if (!statusChecked) {
    return (
      <div style={{ padding: '64px', textAlign: 'center', color: '#52736d' }}>
        <Loader2 size={20} className="animate-spin" style={{ display: 'inline', marginRight: 8, verticalAlign: 'middle' }} />
        Loading…
      </div>
    );
  }

  if (verifiedStatus && verifiedStatus !== 'APPROVED') {
    return <Navigate to="/doctor/profile" replace />;
  }

  return (
    <PageTransition>
      <div style={{ maxWidth: '1160px', margin: '0 auto', padding: '28px 20px 64px' }}>
        {/* Header */}
        <section
          style={{
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'flex-start',
            flexWrap: 'wrap',
            gap: '16px',
            marginBottom: '24px',
          }}
        >
          <div>
            <h1 style={{ fontSize: '28px', fontWeight: 600, color: '#0b3f3a', margin: 0, letterSpacing: '-0.02em' }}>
              Prescriptions
            </h1>
            <div style={{ fontSize: '14px', color: '#52736d', marginTop: '4px' }}>
              Review drafts, digitally sign new prescriptions, void incorrect orders, and download clinical PDFs.
            </div>
          </div>
          <button
            type="button"
            onClick={() => void fetchAll()}
            disabled={loading}
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              gap: '7px',
              padding: '9px 16px',
              borderRadius: '9999px',
              border: '1px solid rgba(15, 23, 42, 0.12)',
              backgroundColor: '#ffffff',
              color: '#0f766e',
              fontSize: '13px',
              fontWeight: 600,
              cursor: loading ? 'wait' : 'pointer',
            }}
          >
            <RefreshCw size={14} className={loading ? 'animate-spin' : ''} />
            Refresh
          </button>
        </section>

        {/* KPI Cards */}
        <section
          style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(auto-fit, minmax(210px, 1fr))',
            gap: '14px',
            marginBottom: '22px',
          }}
        >
          {[
            { label: 'Signed Prescriptions', value: counts.signed, tint: '#ecfdf5', accent: '#059669' },
            { label: 'Drafts Pending Sign', value: counts.draft, tint: '#fef3c7', accent: '#b45309' },
            { label: 'Needs Prescription', value: counts.needsRx, tint: '#eaf6f2', accent: '#0f766e' },
            { label: 'Voided Records', value: counts.voided, tint: '#fef2f2', accent: '#b91c1c' },
          ].map(kpi => (
            <div
              key={kpi.label}
              style={{
                backgroundColor: '#ffffff',
                borderRadius: '16px',
                border: '1px solid rgba(15, 23, 42, 0.09)',
                padding: '16px 20px',
                boxShadow: '0 2px 10px rgba(20, 60, 55, 0.04)',
              }}
            >
              <div style={{ fontSize: '12px', fontWeight: 600, color: '#52736d', marginBottom: '6px' }}>{kpi.label}</div>
              <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                <span style={{ fontSize: '28px', fontWeight: 700, color: '#0b3f3a', lineHeight: 1 }}>{kpi.value}</span>
                <span
                  style={{
                    width: 10,
                    height: 10,
                    borderRadius: '50%',
                    backgroundColor: kpi.accent,
                    boxShadow: `0 0 0 4px ${kpi.tint}`,
                  }}
                />
              </div>
            </div>
          ))}
        </section>

        {/* Filter & Search Bar */}
        <div
          style={{
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            flexWrap: 'wrap',
            gap: '12px',
            marginBottom: '20px',
            padding: '14px 18px',
            backgroundColor: '#ffffff',
            borderRadius: '16px',
            border: '1px solid rgba(15, 23, 42, 0.09)',
          }}
        >
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px' }}>
            {(
              [
                ['ALL', `All (${counts.total + counts.needsRx})`],
                ['SIGNED', `Signed (${counts.signed})`],
                ['DRAFT', `Drafts (${counts.draft})`],
                ['NEEDS_RX', `Needs Rx (${counts.needsRx})`],
                ['VOIDED', `Voided (${counts.voided})`],
              ] as [RxFilter, string][]
            ).map(([key, label]) => {
              const active = filter === key;
              return (
                <button
                  key={key}
                  type="button"
                  onClick={() => setFilter(key)}
                  style={{
                    padding: '7px 14px',
                    borderRadius: '9999px',
                    border: active ? '1px solid #0f766e' : '1px solid rgba(15, 23, 42, 0.1)',
                    backgroundColor: active ? '#0f766e' : '#f8fbfa',
                    color: active ? '#ffffff' : '#334155',
                    fontSize: '12.5px',
                    fontWeight: 600,
                    cursor: 'pointer',
                  }}
                >
                  {label}
                </button>
              );
            })}
          </div>

          <div style={{ position: 'relative', minWidth: '240px', flex: '1 1 240px', maxWidth: '340px' }}>
            <Search
              size={15}
              color="#64748b"
              style={{ position: 'absolute', left: 12, top: '50%', transform: 'translateY(-50%)', pointerEvents: 'none' }}
            />
            <input
              type="text"
              value={searchQuery}
              onChange={e => setSearchQuery(e.target.value)}
              placeholder="Search patient, complaint, or drug…"
              style={{
                width: '100%',
                padding: '8px 12px 8px 34px',
                borderRadius: '9999px',
                border: '1px solid rgba(15, 23, 42, 0.14)',
                fontSize: '13px',
                color: '#0b3f3a',
                backgroundColor: '#f8fbfa',
                outline: 'none',
                boxSizing: 'border-box',
              }}
            />
          </div>
        </div>

        {error && (
          <div
            style={{
              display: 'flex',
              alignItems: 'center',
              gap: '8px',
              padding: '12px 16px',
              borderRadius: '12px',
              backgroundColor: '#fef2f2',
              border: '1px solid #fecaca',
              color: '#b91c1c',
              fontSize: '13px',
              marginBottom: '16px',
            }}
          >
            <AlertCircle size={16} />
            <span>{error}</span>
          </div>
        )}

        {loading && appointments.length === 0 ? (
          <div
            style={{
              padding: '56px 24px',
              textAlign: 'center',
              backgroundColor: '#ffffff',
              borderRadius: '18px',
              border: '1px solid rgba(15, 23, 42, 0.09)',
              color: '#52736d',
            }}
          >
            <Loader2 size={24} className="animate-spin" style={{ display: 'inline', marginBottom: 8 }} />
            <div style={{ fontSize: '14px' }}>Loading prescriptions…</div>
          </div>
        ) : visiblePrescriptions.length === 0 && visibleNeedsRx.length === 0 ? (
          <div
            style={{
              padding: '56px 24px',
              textAlign: 'center',
              backgroundColor: '#ffffff',
              borderRadius: '18px',
              border: '1px solid rgba(15, 23, 42, 0.09)',
              color: '#52736d',
            }}
          >
            <FileText size={36} color="#0f766e" style={{ margin: '0 auto 12px', opacity: 0.65 }} />
            <div style={{ fontSize: '16px', fontWeight: 700, color: '#0b3f3a', marginBottom: 6 }}>
              No matching prescriptions found
            </div>
            <div style={{ fontSize: '13.5px', maxWidth: 460, margin: '0 auto', lineHeight: 1.55 }}>
              {queryNorm || filter !== 'ALL'
                ? 'Try clearing your search or switching status filters.'
                : 'Prescriptions you draft or sign for patient appointments will appear here.'}
            </div>
          </div>
        ) : (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
            {/* Visits needing a prescription */}
            {visibleNeedsRx.length > 0 && (
              <section>
                <div style={{ fontSize: '13px', fontWeight: 700, color: '#0f766e', textTransform: 'uppercase', letterSpacing: '0.06em', marginBottom: '10px' }}>
                  Consultations Without an Active Prescription ({visibleNeedsRx.length})
                </div>
                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(320px, 1fr))', gap: '12px' }}>
                  {visibleNeedsRx.map(appt => (
                    <div
                      key={appt.id}
                      style={{
                        backgroundColor: '#ffffff',
                        borderRadius: '16px',
                        border: '1px solid rgba(15, 23, 42, 0.09)',
                        padding: '16px 18px',
                        display: 'flex',
                        justifyContent: 'space-between',
                        alignItems: 'center',
                        gap: '12px',
                        boxShadow: '0 2px 10px rgba(20, 60, 55, 0.04)',
                      }}
                    >
                      <div style={{ minWidth: 0 }}>
                        <div style={{ fontSize: '15px', fontWeight: 700, color: '#0b3f3a', marginBottom: '2px' }}>
                          {appt.patientName || 'Patient'}
                        </div>
                        <div style={{ fontSize: '12.5px', color: '#52736d', marginBottom: '4px', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                          {appt.chiefComplaint || 'General consultation'}
                        </div>
                        <div style={{ fontSize: '11.5px', color: '#64748b' }}>
                          {formatDate(appt.slotAt)} · {appt.status}
                        </div>
                      </div>
                      <button
                        type="button"
                        onClick={() => setEditorTarget(appt)}
                        style={{
                          display: 'inline-flex',
                          alignItems: 'center',
                          gap: '6px',
                          padding: '8px 14px',
                          borderRadius: '9999px',
                          border: 'none',
                          backgroundColor: '#0f766e',
                          color: '#ffffff',
                          fontSize: '12.5px',
                          fontWeight: 600,
                          cursor: 'pointer',
                          flexShrink: 0,
                        }}
                      >
                        <PenLine size={13} />
                        Write Rx
                      </button>
                    </div>
                  ))}
                </div>
              </section>
            )}

            {/* Existing Prescriptions */}
            {visiblePrescriptions.length > 0 && (
              <section>
                <div style={{ fontSize: '13px', fontWeight: 700, color: '#52736d', textTransform: 'uppercase', letterSpacing: '0.06em', marginBottom: '10px' }}>
                  Issued & Draft Prescriptions ({visiblePrescriptions.length})
                </div>
                <div style={{ display: 'flex', flexDirection: 'column', gap: '14px' }}>
                  {visiblePrescriptions.map(({ rx, appt }) => {
                    const pill = statusPillStyle(rx.status);
                    const targetAppt = appt ?? apptById.get(rx.appointmentId);
                    const canDownload = rx.status === 'SIGNED' || rx.status === 'VOIDED';
                    return (
                      <div
                        key={rx.id}
                        style={{
                          backgroundColor: '#ffffff',
                          borderRadius: '18px',
                          border: '1px solid rgba(15, 23, 42, 0.09)',
                          padding: '20px 22px',
                          boxShadow: '0 4px 16px rgba(20, 60, 55, 0.05)',
                        }}
                      >
                        <div
                          style={{
                            display: 'flex',
                            justifyContent: 'space-between',
                            alignItems: 'flex-start',
                            flexWrap: 'wrap',
                            gap: '12px',
                            paddingBottom: '12px',
                            borderBottom: '1px solid rgba(15, 23, 42, 0.08)',
                            marginBottom: '12px',
                          }}
                        >
                          <div>
                            <div style={{ display: 'flex', alignItems: 'center', gap: '10px', flexWrap: 'wrap' }}>
                              <span style={{ fontSize: '17px', fontWeight: 700, color: '#0b3f3a' }}>
                                {rx.patientName || targetAppt?.patientName || 'Patient'}
                              </span>
                              <span
                                style={{
                                  padding: '3px 10px',
                                  borderRadius: '9999px',
                                  fontSize: '11px',
                                  fontWeight: 700,
                                  backgroundColor: pill.bg,
                                  color: pill.color,
                                }}
                              >
                                {pill.label}
                              </span>
                            </div>
                            <div style={{ fontSize: '13px', color: '#52736d', marginTop: '4px' }}>
                              {targetAppt?.chiefComplaint ? `${targetAppt.chiefComplaint} · ` : ''}
                              {rx.signedAt
                                ? `Signed ${formatDate(rx.signedAt)}`
                                : `Updated ${formatDate(rx.updatedAt || rx.createdAt)}`}
                            </div>
                          </div>

                          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px' }}>
                            {canDownload && (
                              <button
                                type="button"
                                onClick={() => void handleDownloadPdf(rx)}
                                disabled={pdfBusyId === rx.id}
                                style={{
                                  display: 'inline-flex',
                                  alignItems: 'center',
                                  gap: '6px',
                                  padding: '8px 14px',
                                  borderRadius: '9999px',
                                  border: '1px solid rgba(15, 23, 42, 0.14)',
                                  backgroundColor: '#ffffff',
                                  color: '#0b3f3a',
                                  fontSize: '12.5px',
                                  fontWeight: 600,
                                  cursor: pdfBusyId === rx.id ? 'wait' : 'pointer',
                                }}
                              >
                                {pdfBusyId === rx.id ? (
                                  <Loader2 size={13} className="animate-spin" />
                                ) : (
                                  <Download size={13} />
                                )}
                                Download PDF
                              </button>
                            )}
                            {targetAppt && (
                              <button
                                type="button"
                                onClick={() => setEditorTarget(targetAppt)}
                                style={{
                                  display: 'inline-flex',
                                  alignItems: 'center',
                                  gap: '6px',
                                  padding: '8px 14px',
                                  borderRadius: '9999px',
                                  border: 'none',
                                  backgroundColor: rx.status === 'DRAFT' ? '#0f766e' : '#eaf6f2',
                                  color: rx.status === 'DRAFT' ? '#ffffff' : '#0f766e',
                                  fontSize: '12.5px',
                                  fontWeight: 600,
                                  cursor: 'pointer',
                                }}
                              >
                                {rx.status === 'DRAFT' ? <PenLine size={13} /> : <CheckCircle2 size={13} />}
                                {rx.status === 'DRAFT' ? 'Edit & Sign' : 'Manage / Reissue'}
                              </button>
                            )}
                          </div>
                        </div>

                        {/* Medications */}
                        <div style={{ display: 'flex', flexDirection: 'column', gap: '6px' }}>
                          {rx.items.length === 0 ? (
                            <div style={{ fontSize: '13px', color: '#64748b', fontStyle: 'italic' }}>
                              No medication lines added yet.
                            </div>
                          ) : (
                            rx.items.map((item, idx) => (
                              <div
                                key={`${rx.id}-item-${idx}`}
                                style={{
                                  display: 'flex',
                                  alignItems: 'flex-start',
                                  gap: '8px',
                                  fontSize: '13.5px',
                                  color: '#0b3f3a',
                                }}
                              >
                                <Pill size={14} color="#0f766e" style={{ marginTop: 3, flexShrink: 0 }} />
                                <span>{describePrescriptionItem(item)}</span>
                              </div>
                            ))
                          )}
                        </div>

                        {rx.notes && (
                          <div style={{ marginTop: '10px', fontSize: '12.5px', color: '#52736d', backgroundColor: '#f8fbfa', padding: '8px 12px', borderRadius: '10px' }}>
                            <strong>Notes:</strong> {rx.notes}
                          </div>
                        )}

                        {rx.followUpAfterDays != null && (
                          <div style={{ marginTop: '8px', display: 'inline-flex', alignItems: 'center', gap: '6px', fontSize: '12px', color: '#0f766e', fontWeight: 600 }}>
                            <CalendarClock size={13} />
                            Follow-up in {rx.followUpAfterDays} day(s)
                            {rx.followUpNotes ? ` — ${rx.followUpNotes}` : ''}
                          </div>
                        )}

                        {rx.status === 'VOIDED' && rx.voidReason && (
                          <div style={{ marginTop: '8px', fontSize: '12px', color: '#b91c1c' }}>
                            <strong>Void reason:</strong> {rx.voidReason}
                          </div>
                        )}
                      </div>
                    );
                  })}
                </div>
              </section>
            )}
          </div>
        )}
      </div>

      {editorTarget && (
        <PrescriptionEditor
          appointmentId={editorTarget.id}
          patientName={editorTarget.patientName}
          onSigned={() => {
            void refreshAppointmentRx(editorTarget.id);
          }}
          onClose={() => {
            const targetId = editorTarget.id;
            setEditorTarget(null);
            void refreshAppointmentRx(targetId);
          }}
        />
      )}
    </PageTransition>
  );
};
