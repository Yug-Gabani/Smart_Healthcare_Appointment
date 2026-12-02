import React from 'react';
import { describe, expect, it, vi } from 'vitest';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { ChatWidget } from '../../src/features/chatbot/components/ChatWidget';
import * as chatbotApi from '../../src/features/chatbot/api/chatbotApi';
import { PharmacyStore } from '../../src/components/pharmacy/PharmacyStore';
import { DoctorListingPage } from '../../src/components/DoctorListingPage';
import { App } from '../../src/App';
import {
  authApi,
  doctorsApi,
  hospitalsApi,
  notificationsApi,
  pharmacyCommerceApi,
  reviewsApi,
} from '../../src/services/api';

describe('ChatWidget & ChatWindow', () => {
  it('opens, expands, sends a message via stream, confirms clear chat, and closes on Escape', async () => {
    vi.spyOn(chatbotApi, 'streamMessageApi').mockImplementation(async (_msg, _sid, _token, handlers) => {
      handlers.onMetadata?.({ session_id: 'sid-1', route: 'doctors', is_emergency: false });
      handlers.onToken?.('Dr. Asha is available tomorrow.');
      handlers.onCitations?.([{ title: 'Cardiology Roster', section: 'Doctors' }]);
      handlers.onDone?.({
        session_id: 'sid-1',
        message_id: 42,
        suggested_actions: ['Book Visit'],
        info_badge: 'verified',
      });
    });
    const clearSpy = vi.spyOn(chatbotApi, 'clearSessionApi').mockResolvedValue(undefined);

    render(<ChatWidget authToken="jwt-token" userName="Asha" />);

    const launcher = screen.getByRole('button', { name: /Open PulseCare AI Assistant/i });
    fireEvent.click(launcher);

    expect(screen.getByRole('region', { name: /PulseCare Healthcare Chat Widget/i })).toBeInTheDocument();
    expect(screen.getByText('Asha')).toBeInTheDocument();

    const expandBtn = screen.getByRole('button', { name: /Expand to full screen/i });
    fireEvent.click(expandBtn);
    expect(screen.getByRole('region', { name: /PulseCare Full-Screen Healthcare Assistant/i })).toBeInTheDocument();

    const input = screen.getByLabelText('Message Input');
    fireEvent.change(input, { target: { value: 'Find cardiologist' } });
    fireEvent.click(screen.getByRole('button', { name: /Send message/i }));

    await waitFor(() => {
      expect(screen.getByText('Dr. Asha is available tomorrow.')).toBeInTheDocument();
    });

    // Double-step clear confirmation
    fireEvent.click(screen.getByRole('button', { name: /Clear conversation history/i }));
    expect(screen.getByRole('button', { name: /^Clear$/i })).toBeInTheDocument();
    fireEvent.click(screen.getByRole('button', { name: /^Clear$/i }));
    await waitFor(() => {
      expect(clearSpy).toHaveBeenCalled();
    });

    // Escape unexpands first, second Escape closes
    fireEvent.keyDown(window, { key: 'Escape' });
    expect(screen.getByRole('region', { name: /PulseCare Healthcare Chat Widget/i })).toBeInTheDocument();
    fireEvent.keyDown(window, { key: 'Escape' });
    expect(screen.queryByRole('region', { name: /PulseCare Healthcare Chat Widget/i })).not.toBeInTheDocument();
  });
});

describe('PharmacyStore', () => {
  it('loads categories and medicines, filters OTC/RX, and adds item to cart for signed-in patient', async () => {
    vi.spyOn(authApi, 'getSavedAuth').mockReturnValue({
      token: 'tok',
      user: { id: 'p1', email: 'p@test.com', fullName: 'Rohan', role: 'PATIENT' },
    });
    vi.spyOn(pharmacyCommerceApi, 'getCategories').mockResolvedValue([
      { id: 'cat-1', name: 'Pain Relief', description: 'Analgesics', displayOrder: 1 },
    ]);
    vi.spyOn(pharmacyCommerceApi, 'getMedicines').mockResolvedValue({
      content: [
        {
          id: 'med-1',
          name: 'Paracetamol 500mg',
          genericName: 'Acetaminophen',
          manufacturer: 'Cipla',
          pricePaise: 2500,
          stockQuantity: 40,
          requiresPrescription: false,
          dosageForm: 'Tablet',
          strength: '500mg',
          description: 'Fever and pain relief',
        },
      ],
      totalElements: 1,
      totalPages: 1,
      number: 0,
      size: 50,
    });
    vi.spyOn(pharmacyCommerceApi, 'getCart').mockResolvedValue({
      id: 'cart-1',
      items: [],
      totalItems: 0,
      subtotalPaise: 0,
    });
    const addSpy = vi.spyOn(pharmacyCommerceApi, 'addToCart').mockResolvedValue({
      id: 'cart-1',
      items: [],
      totalItems: 1,
      subtotalPaise: 2500,
    });

    render(
      <MemoryRouter>
        <PharmacyStore />
      </MemoryRouter>,
    );

    await waitFor(() => {
      expect(screen.getByText('Paracetamol 500mg')).toBeInTheDocument();
    });

    fireEvent.click(screen.getByRole('button', { name: /^Add$/i }));
    await waitFor(() => {
      expect(addSpy).toHaveBeenCalledWith('med-1', 1);
      expect(screen.getByText(/Added 1 × Paracetamol 500mg to cart/i)).toBeInTheDocument();
    });
  });
});

describe('DoctorListingPage', () => {
  it('displays specialty selection and loads filtered doctors when specialty query is set', async () => {
    vi.spyOn(doctorsApi, 'list').mockResolvedValue([
      {
        id: 'doc-1',
        fullName: 'Dr. Priya Nair',
        specialty: 'Cardiology',
        hospital: 'Apollo Heart',
        consultationFee: 600,
        rating: 4.9,
        reviewCount: 34,
        openSlotCount: 4,
      },
    ]);
    vi.spyOn(hospitalsApi, 'search').mockResolvedValue([]);

    render(
      <MemoryRouter initialEntries={['/doctors?specialty=Cardiology']}>
        <DoctorListingPage />
      </MemoryRouter>,
    );

    await waitFor(() => {
      expect(screen.getByText('Dr. Priya Nair')).toBeInTheDocument();
    });
  });
});

describe('App integration routing', () => {
  it('renders guest landing page and redirects protected /patient route to /login', async () => {
    vi.spyOn(authApi, 'getSavedAuth').mockReturnValue({ token: null, user: null });
    vi.spyOn(reviewsApi, 'landing').mockResolvedValue([]);
    vi.spyOn(notificationsApi, 'list').mockResolvedValue({ notifications: [], unreadCount: 0 });

    const { unmount } = render(
      <MemoryRouter initialEntries={['/']}>
        <App />
      </MemoryRouter>,
    );

    expect(screen.getByText('Pick a specialty to find care')).toBeInTheDocument();
    unmount();

    render(
      <MemoryRouter initialEntries={['/patient']}>
        <App />
      </MemoryRouter>,
    );

    await waitFor(() => {
      expect(screen.getByRole('heading', { name: /Sign In to pulsecare/i })).toBeInTheDocument();
    });
  });
});
