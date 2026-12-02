import React from 'react';
import { describe, expect, it, vi } from 'vitest';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { DoctorReviewModal } from '../../src/components/DoctorReviewModal';
import { SlotPickerModal } from '../../src/components/SlotPickerModal';
import { Header } from '../../src/components/Header';
import { NotificationDrawer } from '../../src/components/NotificationDrawer';
import { NotificationProvider } from '../../src/context/NotificationContext';
import { doctorsApi, notificationsApi, reviewsApi } from '../../src/services/api';
import type { User } from '../../src/types';

describe('DoctorReviewModal', () => {
  it('loads existing review state, toggles tags/comment, and submits a new review', async () => {
    vi.spyOn(reviewsApi, 'getForAppointment').mockResolvedValue(null);
    const submitSpy = vi.spyOn(reviewsApi, 'submit').mockResolvedValue({
      id: 'rev-1',
      appointmentId: 'apt-1',
      doctorId: 'doc-1',
      rating: 5,
      comment: 'Very clear explanation',
      tags: 'Punctual',
      isAnonymous: true,
      createdAt: '2026-12-02T10:00:00Z',
    });
    const onSuccess = vi.fn();

    render(
      <DoctorReviewModal
        isOpen={true}
        onClose={vi.fn()}
        appointmentId="apt-1"
        doctorId="doc-1"
        doctorName="Dr. Mehta"
        doctorSpecialty="Cardiology"
        onSuccess={onSuccess}
      />,
    );

    await waitFor(() => {
      expect(screen.getByRole('button', { name: /Submit Review/i })).toBeInTheDocument();
    });

    fireEvent.click(screen.getByRole('button', { name: 'Punctual' }));
    fireEvent.change(screen.getByRole('textbox'), { target: { value: 'Very clear explanation' } });
    fireEvent.click(screen.getByRole('checkbox', { name: /Post review anonymously/i }));
    fireEvent.click(screen.getByRole('button', { name: /Submit Review/i }));

    await waitFor(() => {
      expect(submitSpy).toHaveBeenCalledWith('apt-1', {
        rating: 5,
        comment: 'Very clear explanation',
        tags: 'Punctual',
        isAnonymous: true,
      });
      expect(screen.getByText('Thank You for Your Feedback!')).toBeInTheDocument();
    });
    expect(onSuccess).toHaveBeenCalledTimes(1);
  });
});

describe('SlotPickerModal', () => {
  it('loads open future slots, switches consultation type, and confirms slot selection', async () => {
    const tomorrow = new Date();
    tomorrow.setDate(tomorrow.getDate() + 1);
    tomorrow.setHours(10, 30, 0, 0);

    vi.spyOn(doctorsApi, 'slots').mockResolvedValue([
      { id: 'slot-excluded', doctorId: 'doc-1', slotAt: tomorrow.toISOString(), booked: false, remainingCapacity: 1 },
      { id: 'slot-open', doctorId: 'doc-1', slotAt: tomorrow.toISOString(), booked: false, remainingCapacity: 1 },
    ]);
    const onConfirm = vi.fn().mockResolvedValue(undefined);

    render(
      <SlotPickerModal
        isOpen={true}
        doctorId="doc-1"
        doctorName="Dr. Mehta"
        title="Schedule Follow-up"
        confirmLabel="Confirm Follow-up"
        excludeSlotId="slot-excluded"
        showConsultationTypeToggle={true}
        onClose={vi.fn()}
        onConfirm={onConfirm}
      />,
    );

    await waitFor(() => {
      expect(screen.getByText('Tomorrow')).toBeInTheDocument();
    });

    fireEvent.click(screen.getByRole('button', { name: /10:30/i }));
    fireEvent.click(screen.getByRole('button', { name: /Confirm Follow-up/i }));

    await waitFor(() => {
      expect(onConfirm).toHaveBeenCalledWith('slot-open', 'VIDEO');
    });
  });
});

describe('Header & NotificationDrawer', () => {
  it('shows unread badge for signed-in patient, opens drawer, and marks notifications read', async () => {
    const patient: User = {
      id: 'p-1',
      email: 'asha@pulsecare.test',
      fullName: 'Asha Patel',
      role: 'PATIENT',
    };
    vi.spyOn(notificationsApi, 'list').mockResolvedValue({
      unreadCount: 1,
      notifications: [
        {
          id: 'n-1',
          type: 'APPOINTMENT_REMINDER',
          title: 'Upcoming Visit',
          message: 'Dr. Mehta starts in 10 minutes',
          read: false,
          actionUrl: '/appointments',
          createdAt: new Date().toISOString(),
        },
      ],
    });
    const markReadSpy = vi.spyOn(notificationsApi, 'markRead').mockResolvedValue({ unreadCount: 0 });

    render(
      <MemoryRouter initialEntries={['/']}>
        <NotificationProvider currentUser={patient}>
          <Header
            currentUser={patient}
            onOpenAuth={vi.fn()}
            onOpenRegister={vi.fn()}
            onLogout={vi.fn()}
            onGetCare={vi.fn()}
            onGoHome={vi.fn()}
          />
          <NotificationDrawer />
          <Routes>
            <Route path="/" element={<div>Home</div>} />
            <Route path="/appointments" element={<div>My Appointments</div>} />
          </Routes>
        </NotificationProvider>
      </MemoryRouter>,
    );

    const notifButton = await screen.findByRole('button', { name: /Notifications/i });
    await waitFor(() => {
      expect(notifButton).toHaveTextContent('1');
    });

    fireEvent.click(notifButton);
    await waitFor(() => {
      expect(screen.getByRole('complementary', { name: /Notifications/i })).toBeInTheDocument();
      expect(screen.getByText('Upcoming Visit')).toBeInTheDocument();
    });

    fireEvent.click(screen.getByText('Upcoming Visit'));
    await waitFor(() => {
      expect(markReadSpy).toHaveBeenCalledWith('n-1');
    });
  });
});
