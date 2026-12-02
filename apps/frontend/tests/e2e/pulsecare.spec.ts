import { expect, test, type Page } from '@playwright/test';

const PATIENT_USER = {
  id: 'pat-1',
  email: 'asha@pulsecare.test',
  fullName: 'Asha Patel',
  role: 'PATIENT',
};

async function mockPulseCareApis(page: Page) {
  await page.route(/\/(api|ai)\//, async (route) => {
    const url = route.request().url();
    const method = route.request().method();

    if (url.includes('/chatbot/stream')) {
      const sseBody = [
        'event: metadata\ndata: {"session_id":"e2e-sid","route":"doctors","is_emergency":false}\n\n',
        'event: token\ndata: {"token":"Dr. Priya Nair (Cardiology) has open slots tomorrow."}\n\n',
        'event: citations\ndata: [{"title":"Cardiology Roster","section":"Doctors"}]\n\n',
        'event: done\ndata: {"session_id":"e2e-sid","message_id":101,"suggested_actions":["Book a Visit"],"info_badge":"verified"}\n\n',
      ].join('');
      return route.fulfill({
        status: 200,
        contentType: 'text/event-stream',
        body: sseBody,
      });
    }

    if (url.includes('/chatbot/sessions/')) {
      return route.fulfill({ status: 200, contentType: 'application/json', body: '{"status":"cleared"}' });
    }

    if (url.includes('/api/auth/register') && method === 'POST') {
      return route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({
          accessToken: 'e2e-access-token',
          refreshToken: 'e2e-refresh-token',
          user: PATIENT_USER,
        }),
      });
    }

    if (url.includes('/api/auth/login') && method === 'POST') {
      return route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({
          accessToken: 'e2e-access-token',
          refreshToken: 'e2e-refresh-token',
          user: PATIENT_USER,
        }),
      });
    }

    if (url.includes('/api/auth/me')) {
      return route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify(PATIENT_USER),
      });
    }

    if (url.includes('/api/v1/reviews/landing')) {
      return route.fulfill({ status: 200, contentType: 'application/json', body: '[]' });
    }

    if (url.includes('/api/v1/hospitals/public/search')) {
      return route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({
          data: [
            {
              id: 'hosp-1',
              name: 'Apollo Heart Institute',
              city: 'Ahmedabad',
              state: 'Gujarat',
              address: 'SG Highway',
              hospitalType: 'Multi-Specialty',
              specialties: ['Cardiology'],
            },
          ],
        }),
      });
    }

    if (url.includes('/api/v1/hospitals')) {
      return route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify([
          {
            id: 'hosp-1',
            name: 'Apollo Heart Institute',
            city: 'Ahmedabad',
            state: 'Gujarat',
            address: 'SG Highway',
            hospitalType: 'Multi-Specialty',
            specialties: ['Cardiology'],
          },
        ]),
      });
    }

    if (url.includes('/api/v1/doctors')) {
      return route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify([
          {
            id: 'doc-1',
            fullName: 'Dr. Priya Nair',
            specialty: 'Cardiology',
            hospital: 'Apollo Heart Institute',
            consultationFee: 600,
            rating: 4.9,
            reviewCount: 42,
            openSlotCount: 3,
          },
        ]),
      });
    }

    if (url.includes('/api/v1/pharmacy/categories')) {
      return route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify([
          { id: 'cat-1', name: 'Pain Relief', description: 'Analgesics', displayOrder: 1 },
        ]),
      });
    }

    if (url.includes('/api/v1/pharmacy/medicines')) {
      return route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({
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
        }),
      });
    }

    if (url.includes('/api/v1/pharmacy/cart/items') && method === 'POST') {
      return route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({
          id: 'cart-1',
          totalItems: 1,
          subtotalPaise: 2500,
          items: [
            {
              id: 'ci-1',
              medicineId: 'med-1',
              medicineName: 'Paracetamol 500mg',
              quantity: 1,
              unitPricePaise: 2500,
              lineTotalPaise: 2500,
              requiresPrescription: false,
              stockQuantity: 40,
            },
          ],
        }),
      });
    }

    if (url.includes('/api/v1/pharmacy/cart')) {
      return route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({
          id: 'cart-1',
          totalItems: 1,
          subtotalPaise: 2500,
          items: [
            {
              id: 'ci-1',
              medicineId: 'med-1',
              medicineName: 'Paracetamol 500mg',
              quantity: 1,
              unitPricePaise: 2500,
              lineTotalPaise: 2500,
              requiresPrescription: false,
              stockQuantity: 40,
            },
          ],
        }),
      });
    }

    if (url.includes('/api/v1/notifications')) {
      return route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({ notifications: [], unreadCount: 0 }),
      });
    }

    return route.fulfill({ status: 200, contentType: 'application/json', body: '[]' });
  });
}

test.describe('PulseCare E2E User Journeys', () => {
  test('landing page loads, searches hospitals, and navigates to Cardiology doctors', async ({ page }) => {
    await mockPulseCareApis(page);
    await page.goto('/');

    await expect(page.getByRole('heading', { name: /See a doctor before your symptom gets worse/i })).toBeVisible();

    const searchBox = page.getByPlaceholder(/Apollo, Lilavati, Kokilaben/i);
    await searchBox.fill('Apollo');
    await expect(page.getByText('Apollo Heart Institute')).toBeVisible();

    await page.getByRole('button', { name: /Cardiology/i }).click();
    await expect(page).toHaveURL(/\/doctors\?specialty=Cardiology/);
    await expect(page.getByText('Dr. Priya Nair')).toBeVisible();
  });

  test('unauthenticated protected route redirects to login and signup validates password strength', async ({ page }) => {
    await mockPulseCareApis(page);

    await page.goto('/patient');
    await expect(page).toHaveURL(/\/login\?next=%2Fpatient/);
    await expect(page.getByRole('heading', { name: /Sign In to pulsecare/i })).toBeVisible();

    await page.goto('/signup');
    await page.getByLabel(/Full Legal Name/i).fill('Asha Patel');
    await page.getByLabel(/Email Address/i).fill('asha@pulsecare.test');

    const pwInput = page.getByLabel(/Password \(min 8 chars/i);
    await pwInput.fill('abc');
    await expect(page.getByText('Weak')).toBeVisible();

    await pwInput.fill('StrongPass1!');
    await expect(page.getByText('Strong')).toBeVisible();

    await page.getByRole('button', { name: /Create pulsecare Account/i }).click();
    await expect(page).toHaveURL('/');
  });

  test('authenticated patient browses PharmacyStore and adds medicine to cart', async ({ page }) => {
    await mockPulseCareApis(page);
    await page.addInitScript((user) => {
      localStorage.setItem('pulsecare_access_token', 'e2e-access-token');
      localStorage.setItem('pulsecare_refresh_token', 'e2e-refresh-token');
      localStorage.setItem('pulsecare_user', JSON.stringify(user));
    }, PATIENT_USER);

    await page.goto('/store');
    await expect(page.getByText('Paracetamol 500mg')).toBeVisible();

    await page.getByRole('button', { name: /^Add$/i }).click();
    await expect(page.getByText(/Added 1 × Paracetamol 500mg to cart/i)).toBeVisible();

    await page.goto('/cart');
    await expect(page.getByText('Paracetamol 500mg')).toBeVisible();
  });

  test('PulseCare AI Chatbot widget streams response and citations', async ({ page }) => {
    await mockPulseCareApis(page);
    await page.goto('/');

    await page.getByRole('button', { name: /Open PulseCare AI Assistant/i }).click();
    await expect(page.getByRole('region', { name: /PulseCare Healthcare Chat Widget/i })).toBeVisible();

    await page.getByLabel('Message Input').fill('Find cardiologist');
    await page.getByRole('button', { name: /Send message/i }).click();

    await expect(page.getByText(/Dr\. Priya Nair \(Cardiology\) has open slots tomorrow\./i)).toBeVisible();
    await page.getByRole('button', { name: /1 Verified Source & Citations/i }).click();
    await expect(page.getByText('Cardiology Roster')).toBeVisible();
  });
});

