import React from 'react';
import { describe, expect, it, vi } from 'vitest';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { VideoConsultationRoom } from '../../src/components/VideoConsultationRoom';
import { appointmentsApi, consultationsApi } from '../../src/services/api';
import type { Appointment, ConsultationSession, User } from '../../src/types';

const PATIENT_USER: User = {
  id: 'pat-1',
  email: 'asha@pulsecare.test',
  fullName: 'Asha Patel',
  role: 'PATIENT',
};

function makeSession(overrides: Partial<ConsultationSession> = {}): ConsultationSession {
  return {
    id: 'sess-1',
    appointmentId: 'apt-1',
    roomId: 'room-123',
    status: 'SCHEDULED',
    canJoin: true,
    joinMessage: 'Room is open',
    slotAt: '2026-12-03T10:00:00Z',
    doctorName: 'Dr. Priya Nair',
    patientName: 'Asha Patel',
    startedAt: null,
    endedAt: null,
    transcript: null,
    summaryChiefComplaint: null,
    summaryCommunication: null,
    summaryObservations: null,
    summaryDoctorAdvice: null,
    summaryPrescribedActions: null,
    summaryFollowUp: null,
    createdAt: '2026-12-03T09:45:00Z',
    ...overrides,
  };
}

function makeAppointment(overrides: Partial<Appointment> = {}): Appointment {
  return {
    id: 'apt-1',
    patientId: 'pat-1',
    doctorId: 'doc-1',
    doctorName: 'Dr. Priya Nair',
    doctorSpecialty: 'Cardiology',
    slotAt: '2026-12-03T10:00:00Z',
    status: 'CONFIRMED',
    consultationType: 'VIDEO',
    createdAt: '2026-12-03T09:00:00Z',
    ...overrides,
  } as Appointment;
}

describe('VideoConsultationRoom DR-09 Pre-Join Consent Gate', () => {
  it('blocks media capture and session start until consent is checked and confirmed', async () => {
    const getUserMediaSpy = vi.fn().mockResolvedValue({
      getTracks: () => [],
      getVideoTracks: () => [],
      getAudioTracks: () => [],
    } as unknown as MediaStream);
    Object.defineProperty(navigator, 'mediaDevices', {
      value: { getUserMedia: getUserMediaSpy },
      configurable: true,
    });

    vi.spyOn(consultationsApi, 'getSession').mockResolvedValue(makeSession());
    vi.spyOn(appointmentsApi, 'get').mockResolvedValue(makeAppointment());
    const startSpy = vi.spyOn(consultationsApi, 'start').mockResolvedValue(
      makeSession({ status: 'IN_PROGRESS', startedAt: '2026-12-03T10:00:05Z' }),
    );
    vi.spyOn(consultationsApi, 'pollSignals').mockResolvedValue([]);
    vi.spyOn(consultationsApi, 'getDialogue').mockResolvedValue([]);

    render(
      <MemoryRouter initialEntries={['/consultation/apt-1']}>
        <Routes>
          <Route path="/consultation/:appointmentId" element={<VideoConsultationRoom currentUser={PATIENT_USER} />} />
          <Route path="/appointments" element={<div>Appointments List</div>} />
        </Routes>
      </MemoryRouter>,
    );

    await waitFor(() => {
      expect(screen.getByRole('dialog', { name: /Before Joining Your Video Consultation/i })).toBeInTheDocument();
    });

    const joinBtn = screen.getByRole('button', { name: /I Agree & Join Consultation/i });
    expect(joinBtn).toBeDisabled();
    expect(getUserMediaSpy).not.toHaveBeenCalled();
    expect(startSpy).not.toHaveBeenCalled();

    fireEvent.click(screen.getByRole('checkbox'));
    expect(joinBtn).toBeEnabled();
    fireEvent.click(joinBtn);

    await waitFor(() => {
      expect(getUserMediaSpy).toHaveBeenCalledTimes(1);
    });
    expect(startSpy).toHaveBeenCalledWith('apt-1');
    expect(screen.queryByRole('dialog', { name: /Before Joining Your Video Consultation/i })).not.toBeInTheDocument();
  });

  it('navigates away on decline without capturing media or starting consultation', async () => {
    const getUserMediaSpy = vi.fn();
    Object.defineProperty(navigator, 'mediaDevices', {
      value: { getUserMedia: getUserMediaSpy },
      configurable: true,
    });
    vi.spyOn(window.history, 'length', 'get').mockReturnValue(1);

    vi.spyOn(consultationsApi, 'getSession').mockResolvedValue(makeSession());
    vi.spyOn(appointmentsApi, 'get').mockResolvedValue(makeAppointment());
    const startSpy = vi.spyOn(consultationsApi, 'start');

    render(
      <MemoryRouter initialEntries={['/consultation/apt-1']}>
        <Routes>
          <Route path="/consultation/:appointmentId" element={<VideoConsultationRoom currentUser={PATIENT_USER} />} />
          <Route path="/appointments" element={<div>Appointments List</div>} />
        </Routes>
      </MemoryRouter>,
    );

    await waitFor(() => {
      expect(screen.getByRole('button', { name: /Decline & Go Back/i })).toBeInTheDocument();
    });

    fireEvent.click(screen.getByRole('button', { name: /Decline & Go Back/i }));

    await waitFor(() => {
      expect(screen.getByText('Appointments List')).toBeInTheDocument();
    });
    expect(getUserMediaSpy).not.toHaveBeenCalled();
    expect(startSpy).not.toHaveBeenCalled();
  });

  it('shows post-visit summary directly for COMPLETED consultations without blocking on consent', async () => {
    vi.spyOn(consultationsApi, 'getSession').mockResolvedValue(
      makeSession({
        status: 'COMPLETED',
        canJoin: false,
        summaryChiefComplaint: 'Mild seasonal fever',
      }),
    );
    vi.spyOn(appointmentsApi, 'get').mockResolvedValue(makeAppointment({ status: 'COMPLETED' }));

    render(
      <MemoryRouter initialEntries={['/consultation/apt-1']}>
        <Routes>
          <Route path="/consultation/:appointmentId" element={<VideoConsultationRoom currentUser={PATIENT_USER} />} />
        </Routes>
      </MemoryRouter>,
    );

    await waitFor(() => {
      expect(screen.getByText(/Mild seasonal fever/i)).toBeInTheDocument();
    });
    expect(screen.queryByRole('dialog', { name: /Before Joining Your Video Consultation/i })).not.toBeInTheDocument();
  });
});
