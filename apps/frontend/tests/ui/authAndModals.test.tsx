import React from 'react';
import { describe, expect, it, vi } from 'vitest';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { AuthPage } from '../../src/components/AuthPage';
import { ForgotPasswordPage } from '../../src/components/ForgotPasswordPage';
import { CancelRefundModal } from '../../src/components/CancelRefundModal';
import { authApi, paymentsApi } from '../../src/services/api';

describe('AuthPage', () => {
  it('renders login form, submits credentials, and handles auth error', async () => {
    const loginSpy = vi.spyOn(authApi, 'login').mockRejectedValueOnce(new Error('Invalid credentials'));
    const onLoginSuccess = vi.fn();

    render(
      <MemoryRouter initialEntries={['/login']}>
        <Routes>
          <Route path="/login" element={<AuthPage onLoginSuccess={onLoginSuccess} currentUser={null} />} />
          <Route path="/signup" element={<AuthPage onLoginSuccess={onLoginSuccess} currentUser={null} />} />
          <Route path="/auth/forgot-password" element={<div>Forgot Password</div>} />
          <Route path="/" element={<div>Landing Home</div>} />
        </Routes>
      </MemoryRouter>,
    );

    expect(screen.getByRole('heading', { name: /Sign In to pulsecare/i })).toBeInTheDocument();
    fireEvent.change(screen.getByLabelText(/Email Address/i), { target: { value: 'Patient@Test.com' } });
    fireEvent.change(screen.getByLabelText(/^Password$/i), { target: { value: 'StrongPass1!' } });
    fireEvent.click(screen.getByRole('button', { name: /Sign In to pulsecare/i }));

    await waitFor(() => {
      expect(screen.getByText('Invalid credentials')).toBeInTheDocument();
    });
    expect(loginSpy).toHaveBeenCalledWith('patient@test.com', 'StrongPass1!');

    loginSpy.mockResolvedValueOnce({
      accessToken: 'tok-1',
      refreshToken: 'ref-1',
      user: { id: 'u1', email: 'patient@test.com', fullName: 'Asha', role: 'PATIENT' },
    });
    const saveSpy = vi.spyOn(authApi, 'saveAuth').mockImplementation(() => {});

    fireEvent.click(screen.getByRole('button', { name: /Sign In to pulsecare/i }));
    await waitFor(() => {
      expect(screen.getByText(/Authentication successful/i)).toBeInTheDocument();
    });
    expect(saveSpy).toHaveBeenCalledTimes(1);
    await waitFor(() => {
      expect(onLoginSuccess).toHaveBeenCalled();
    });
  });

  it('switches to signup mode, validates password rules, and shows doctor fields', async () => {
    const registerSpy = vi.spyOn(authApi, 'register').mockResolvedValue({
      accessToken: 'tok-2',
      refreshToken: 'ref-2',
      user: { id: 'u2', email: 'new@test.com', fullName: 'Rohan', role: 'PATIENT' },
    });
    const saveSpy = vi.spyOn(authApi, 'saveAuth').mockImplementation(() => {});

    render(
      <MemoryRouter initialEntries={['/signup']}>
        <Routes>
          <Route path="/login" element={<AuthPage onLoginSuccess={vi.fn()} currentUser={null} />} />
          <Route path="/signup" element={<AuthPage onLoginSuccess={vi.fn()} currentUser={null} />} />
          <Route path="/" element={<div>Landing</div>} />
        </Routes>
      </MemoryRouter>,
    );

    expect(screen.getByText('Create an Account')).toBeInTheDocument();
    fireEvent.change(screen.getByLabelText(/Full Legal Name/i), { target: { value: 'Rohan Shah' } });
    fireEvent.change(screen.getByLabelText(/Email Address/i), { target: { value: 'rohan@test.com' } });
    fireEvent.change(screen.getByLabelText(/Password \(min 8 chars/i), { target: { value: 'weak' } });
    expect(screen.getByText('Weak')).toBeInTheDocument();

    fireEvent.click(screen.getByText('Doctor'));
    expect(screen.getByText('Clinical details')).toBeInTheDocument();
    expect(screen.getByLabelText(/Medical registration number/i)).toBeInTheDocument();

    fireEvent.click(screen.getByText('Patient'));
    fireEvent.change(screen.getByLabelText(/Password \(min 8 chars/i), { target: { value: 'StrongPass1!' } });
    expect(screen.getByText('Strong')).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /Create pulsecare Account/i }));
    await waitFor(() => {
      expect(registerSpy).toHaveBeenCalledWith(
        expect.objectContaining({
          email: 'rohan@test.com',
          fullName: 'Rohan Shah',
          role: 'PATIENT',
        }),
      );
    });
    expect(saveSpy).toHaveBeenCalledTimes(1);
  });
});

describe('ForgotPasswordPage', () => {
  it('completes the 3-step OTP password reset flow', async () => {
    vi.spyOn(authApi, 'requestPasswordOtp').mockResolvedValue({ message: 'OTP sent' });
    vi.spyOn(authApi, 'verifyPasswordOtp').mockResolvedValue({ valid: true, message: 'OK' });
    vi.spyOn(authApi, 'confirmPasswordOtp').mockResolvedValue({ message: 'Updated' });
    vi.spyOn(authApi, 'logout').mockImplementation(() => {});

    render(
      <MemoryRouter initialEntries={['/auth/forgot-password']}>
        <Routes>
          <Route path="/auth/forgot-password" element={<ForgotPasswordPage />} />
          <Route path="/login" element={<div>Login</div>} />
        </Routes>
      </MemoryRouter>,
    );

    fireEvent.change(screen.getByLabelText(/Registered email address/i), { target: { value: 'user@test.com' } });
    fireEvent.click(screen.getByRole('button', { name: /Send 6-digit OTP/i }));

    await waitFor(() => {
      expect(screen.getByLabelText(/6-digit OTP/i)).toBeInTheDocument();
    });

    fireEvent.change(screen.getByLabelText(/6-digit OTP/i), { target: { value: '123456' } });
    fireEvent.click(screen.getByRole('button', { name: /Verify OTP/i }));

    await waitFor(() => {
      expect(screen.getByLabelText(/^New password$/i)).toBeInTheDocument();
    });

    fireEvent.change(screen.getByLabelText(/^New password$/i), { target: { value: 'StrongPass1!' } });
    fireEvent.change(screen.getByLabelText(/Confirm new password/i), { target: { value: 'StrongPass1!' } });
    fireEvent.click(screen.getByRole('button', { name: /Update password/i }));

    await waitFor(() => {
      expect(screen.getByText(/Your password has been verified via OTP and updated/i)).toBeInTheDocument();
    });
  });
});

describe('CancelRefundModal', () => {
  it('returns null when closed, fetches preview when open, and confirms cancellation', async () => {
    const previewSpy = vi.spyOn(paymentsApi, 'getRefundPreview').mockResolvedValue({
      appointmentId: 'apt-1',
      canCancel: true,
      tier: 'FULL_100',
      refundPercentage: 100,
      originalAmountPaise: 50000,
      refundAmountPaise: 50000,
      retentionAmountPaise: 0,
      hoursRemaining: 30,
      policyDescription: 'Full refund when cancelled >= 24h prior.',
    });
    const cancelSpy = vi.spyOn(paymentsApi, 'cancelAndRefund').mockResolvedValue({
      appointmentId: 'apt-1',
      status: 'CANCELLED',
      refundStatus: 'PROCESSED',
      refundId: 'rfnd_123',
      refundPercentage: 100,
      tier: 'FULL_100',
      originalAmountPaise: 50000,
      refundAmountPaise: 50000,
      retentionAmountPaise: 0,
      message: 'Cancelled',
    });
    const onSuccess = vi.fn();

    const { rerender } = render(
      <CancelRefundModal isOpen={false} appointmentId="apt-1" onClose={vi.fn()} onSuccess={onSuccess} />,
    );
    expect(screen.queryByText(/Cancel Appointment & Refund/i)).not.toBeInTheDocument();

    rerender(
      <CancelRefundModal
        isOpen={true}
        appointmentId="apt-1"
        doctorName="Dr. Sarah"
        onClose={vi.fn()}
        onSuccess={onSuccess}
      />,
    );

    await waitFor(() => {
      expect(previewSpy).toHaveBeenCalledWith('apt-1', undefined);
      expect(screen.getByText(/Confirm & Process Refund/i)).toBeInTheDocument();
    });

    fireEvent.change(screen.getByPlaceholderText(/Personal schedule change/i), {
      target: { value: 'Rescheduling' },
    });
    fireEvent.click(screen.getByRole('button', { name: /Confirm & Process Refund/i }));

    await waitFor(() => {
      expect(cancelSpy).toHaveBeenCalledWith('apt-1', {
        reason: 'Rescheduling',
        simulatedHoursRemaining: undefined,
      });
      expect(screen.getByText('Appointment Cancelled')).toBeInTheDocument();
      expect(screen.getByText('rfnd_123')).toBeInTheDocument();
    });
    expect(onSuccess).toHaveBeenCalledTimes(1);
  });
});
