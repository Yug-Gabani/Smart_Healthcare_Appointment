import React from 'react';
import { describe, expect, it, vi } from 'vitest';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { ProtectedRoute } from '../../src/components/ProtectedRoute';
import { PasswordStrengthMeter } from '../../src/components/PasswordStrengthMeter';
import { CustomCheckbox } from '../../src/components/CustomCheckbox';
import { CustomSelect } from '../../src/components/CustomSelect';
import { SpecialtyGrid } from '../../src/components/SpecialtyGrid';
import { SafetyDisclaimer } from '../../src/components/SafetyDisclaimer';
import { ExplainTriage } from '../../src/components/ExplainTriage';
import type { User } from '../../src/types';

function makeUser(role: User['role']): User {
  return {
    id: 'u-1',
    email: 'user@pulsecare.test',
    fullName: 'Test User',
    role,
  };
}

describe('ProtectedRoute', () => {
  it('redirects unauthenticated visitors to /login preserving the requested path', () => {
    render(
      <MemoryRouter initialEntries={['/book?specialty=Cardiology']}>
        <Routes>
          <Route
            path="/book"
            element={
              <ProtectedRoute user={null} roles={['PATIENT']}>
                <div>Protected Booking</div>
              </ProtectedRoute>
            }
          />
          <Route path="/login" element={<div>Login Page</div>} />
        </Routes>
      </MemoryRouter>,
    );
    expect(screen.getByText('Login Page')).toBeInTheDocument();
    expect(screen.queryByText('Protected Booking')).not.toBeInTheDocument();
  });

  it('redirects authenticated users with a disallowed role to their role home', () => {
    const cases: Array<{ role: User['role']; dest: string; text: string }> = [
      { role: 'ADMIN', dest: '/admin', text: 'Admin Home' },
      { role: 'PHARMACIST', dest: '/pharmacy', text: 'Pharmacy Home' },
      { role: 'DOCTOR', dest: '/doctor', text: 'Doctor Home' },
      { role: 'PATIENT', dest: '/patient', text: 'Patient Home' },
    ];

    for (const c of cases) {
      const allowedRole = c.role === 'PATIENT' ? 'ADMIN' : 'PATIENT';
      const { unmount } = render(
        <MemoryRouter initialEntries={['/restricted']}>
          <Routes>
            <Route
              path="/restricted"
              element={
                <ProtectedRoute user={makeUser(c.role)} roles={[allowedRole]}>
                  <div>Restricted</div>
                </ProtectedRoute>
              }
            />
            <Route path={c.dest} element={<div>{c.text}</div>} />
          </Routes>
        </MemoryRouter>,
      );
      expect(screen.getByText(c.text)).toBeInTheDocument();
      unmount();
    }
  });

  it('renders protected children when user role is authorized', () => {
    render(
      <MemoryRouter initialEntries={['/patient']}>
        <Routes>
          <Route
            path="/patient"
            element={
              <ProtectedRoute user={makeUser('PATIENT')} roles={['PATIENT']}>
                <div>Patient Portal</div>
              </ProtectedRoute>
            }
          />
        </Routes>
      </MemoryRouter>,
    );
    expect(screen.getByText('Patient Portal')).toBeInTheDocument();
  });
});

describe('PasswordStrengthMeter', () => {
  it('shows empty, weak, fair, good, and strong levels with checklist items', () => {
    const { rerender } = render(<PasswordStrengthMeter password="" />);
    expect(screen.getByText('Required')).toBeInTheDocument();
    expect(screen.getByText('8+ characters')).toBeInTheDocument();

    rerender(<PasswordStrengthMeter password="ab" />);
    expect(screen.getByText('Weak')).toBeInTheDocument();

    rerender(<PasswordStrengthMeter password="Abcdefgh" />);
    expect(screen.getByText('Fair')).toBeInTheDocument();

    rerender(<PasswordStrengthMeter password="Abcdefg1" />);
    expect(screen.getByText('Good')).toBeInTheDocument();

    rerender(<PasswordStrengthMeter password="StrongPass1!" />);
    expect(screen.getByText('Strong')).toBeInTheDocument();
  });
});

describe('CustomCheckbox', () => {
  it('toggles checked state and respects disabled', () => {
    const onChange = vi.fn();
    const { rerender } = render(
      <CustomCheckbox checked={false} onChange={onChange} label="Accept Terms" />,
    );
    const checkbox = screen.getByRole('checkbox', { name: /accept terms/i });
    expect(checkbox).not.toBeChecked();
    fireEvent.click(checkbox);
    expect(onChange).toHaveBeenCalledWith(true);

    rerender(<CustomCheckbox checked={true} disabled onChange={onChange} label="Accept Terms" />);
    expect(screen.getByRole('checkbox', { name: /accept terms/i })).toBeDisabled();
  });
});

describe('CustomSelect', () => {
  it('opens, filters searchable options, selects an option, and closes on Escape', async () => {
    const onChange = vi.fn();
    const options = [
      'Cardiology',
      'Dermatology',
      'Neurology',
      'Orthopedics',
      'Pediatrics',
      'Psychiatry',
      'Ophthalmology',
    ];
    render(
      <CustomSelect
        value=""
        options={options}
        onChange={onChange}
        placeholder="Pick specialty"
        variant="input"
      />,
    );

    const trigger = screen.getByRole('button', { name: /pick specialty/i });
    fireEvent.click(trigger);

    const searchInput = screen.getByRole('textbox');
    fireEvent.change(searchInput, { target: { value: 'card' } });
    expect(screen.getByText('Cardiology')).toBeInTheDocument();
    expect(screen.queryByText('Dermatology')).not.toBeInTheDocument();

    fireEvent.click(screen.getByText('Cardiology'));
    expect(onChange).toHaveBeenCalledWith('Cardiology');

    fireEvent.click(trigger);
    expect(screen.getByRole('textbox')).toBeInTheDocument();
    fireEvent.keyDown(document, { key: 'Escape' });
    await waitFor(() => {
      expect(screen.queryByRole('textbox')).not.toBeInTheDocument();
    });
  });
});

describe('SpecialtyGrid', () => {
  it('renders specialty cards and navigates to /doctors with specialty query', () => {
    render(
      <MemoryRouter initialEntries={['/']}>
        <Routes>
          <Route path="/" element={<SpecialtyGrid />} />
          <Route path="/doctors" element={<div>Doctors Directory</div>} />
        </Routes>
      </MemoryRouter>,
    );

    expect(screen.getByText('Pick a specialty to find care')).toBeInTheDocument();
    expect(screen.getByText('General Medicine')).toBeInTheDocument();
    fireEvent.click(screen.getByRole('button', { name: /cardiology/i }));
    expect(screen.getByText('Doctors Directory')).toBeInTheDocument();
  });
});

describe('SafetyDisclaimer & ExplainTriage', () => {
  it('renders safety governance principles', () => {
    render(<SafetyDisclaimer />);
    expect(screen.getByText('Clinical Safety Principles & Audit Framework')).toBeInTheDocument();
    expect(screen.getByText(/AI Output is Strictly Advisory/i)).toBeInTheDocument();
    expect(screen.getByText(/Mandatory Doctor Overrides Tracking/i)).toBeInTheDocument();
    expect(screen.getByText(/Patient Consent & Telehealth Recording Safeguards/i)).toBeInTheDocument();
  });

  it('renders triage explanation details and invokes action callback', () => {
    const onBook = vi.fn();
    render(
      <ExplainTriage
        currentAssessment={{
          urgency: 'URGENT',
          rationale: 'Persistent high fever over 3 days.',
          suggestedSpecialty: 'General Medicine',
          chiefComplaint: 'High fever',
          symptoms: ['Fever', 'Chills'],
          painLevel: 6,
          durationDays: 3,
          fever: true,
          chestPain: false,
          shortnessOfBreath: false,
          aiPowered: true,
        }}
        onBookOrChange={onBook}
      />,
    );

    expect(screen.getByText(/Your case was marked urgent/i)).toBeInTheDocument();
    expect(screen.getByText(/88% Match/i)).toBeInTheDocument();
    expect(screen.getByText('High fever')).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /update symptoms/i }));
    fireEvent.click(screen.getByRole('button', { name: /proceed with doctor consultation/i }));
    expect(onBook).toHaveBeenCalledTimes(2);
  });
});
