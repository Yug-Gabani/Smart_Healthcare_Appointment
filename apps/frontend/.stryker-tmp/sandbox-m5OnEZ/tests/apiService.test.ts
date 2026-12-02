// @ts-nocheck
import { describe, it, beforeEach, afterEach } from 'node:test';
import assert from 'node:assert/strict';

import {
  resolveApiBase,
  authApi,
  doctorsApi,
  slotsApi,
  publicHospitalsApi,
  hospitalsApi,
  profileApi,
  triageApi,
  appointmentsApi,
  earlyInvitationsApi,
  prescriptionsApi,
  doctorProfileApi,
  pharmacyApi,
  patientOrdersApi,
  adminDoctorsApi,
  adminApi,
  filesApi,
  reviewsApi,
  complianceApi,
  consultationsApi,
  aiAdvisorApi,
  paymentsApi,
  pharmacyCommerceApi,
  notificationsApi,
} from '../src/services/api.ts';

describe('frontend api.ts service layer', () => {
  const realFetch = globalThis.fetch;
  const origLocalStorage = (globalThis as Record<string, unknown>).localStorage;
  const origDoc = (globalThis as Record<string, unknown>).document;
  const origWin = (globalThis as Record<string, unknown>).window;

  let store: Map<string, string>;
  let requests: Array<{ url: string; method: string; auth?: string }>;

  beforeEach(() => {
    store = new Map();
    requests = [];

    (globalThis as Record<string, unknown>).localStorage = {
      getItem: (k: string) => store.get(k) ?? null,
      setItem: (k: string, v: string) => {
        store.set(k, v);
      },
      removeItem: (k: string) => {
        store.delete(k);
      },
    };

    (globalThis as Record<string, unknown>).document = {
      createElement: () => ({ href: '', download: '', click: () => {} }),
      body: { appendChild: () => {}, removeChild: () => {} },
    };

    (globalThis as Record<string, unknown>).window = {
      URL: {
        createObjectURL: () => 'blob:test',
        revokeObjectURL: () => {},
      },
    };

    globalThis.fetch = (async (url: unknown, init?: RequestInit) => {
      const headers = (init?.headers as Record<string, string>) ?? {};
      requests.push({
        url: String(url),
        method: init?.method ?? 'GET',
        auth: headers.Authorization,
      });
      return new Response(JSON.stringify({ success: true, data: { ok: true } }), { status: 200 });
    }) as typeof fetch;
  });

  afterEach(() => {
    globalThis.fetch = realFetch;
    (globalThis as Record<string, unknown>).localStorage = origLocalStorage;
    (globalThis as Record<string, unknown>).document = origDoc;
    (globalThis as Record<string, unknown>).window = origWin;
  });

  it('handles auth lifecycle, silent 401 refresh deduplication, and error parsing', async () => {
    const tokenData = {
      accessToken: 'acc-1',
      refreshToken: 'ref-1',
      tokenType: 'Bearer',
      user: { id: 'u1', email: 'a@b.com', fullName: 'A', role: 'PATIENT' as const },
    };
    authApi.saveAuth(tokenData);
    assert.equal(authApi.getSavedAuth().token, 'acc-1');

    store.set('pulsecare_user', '{bad-json');
    assert.equal(authApi.getSavedAuth().user, null);

    await authApi.login('a@b.com', 'Pass1!');
    await authApi.register({ email: 'a@b.com', password: 'Pass1!', fullName: 'A', role: 'PATIENT' });
    await authApi.getMe();
    await authApi.requestPasswordReset('a@b.com');
    await authApi.confirmPasswordReset('tok', 'Pass1!');
    await authApi.requestPasswordOtp('a@b.com');
    await authApi.verifyPasswordOtp('a@b.com', '123456');
    await authApi.confirmPasswordOtp('a@b.com', '123456', 'Pass1!');
    await authApi.instantPasswordReset('a@b.com', 'Pass1!');
    assert.equal(await authApi.checkHealth(), true);

    // Concurrent 401 refresh deduplication -> refresh succeeds once and replays both requests
    store.set('pulsecare_token', 'expired-tok');
    store.set('pulsecare_refresh', 'ref-1');
    let refreshCount = 0;
    globalThis.fetch = (async (url: unknown) => {
      const u = String(url);
      if (u.endsWith('/auth/refresh')) {
        refreshCount++;
        return new Response(
          JSON.stringify({
            data: {
              accessToken: 'fresh-acc',
              refreshToken: 'fresh-ref',
              user: tokenData.user,
            },
          }),
          { status: 200 },
        );
      }
      if (store.get('pulsecare_token') === 'expired-tok') {
        return new Response(JSON.stringify({ message: 'Expired' }), { status: 401 });
      }
      return new Response(JSON.stringify({ data: { id: 'ok' } }), { status: 200 });
    }) as typeof fetch;

    const [r1, r2] = await Promise.all([profileApi.get(), notificationsApi.list()]);
    assert.ok(r1);
    assert.ok(r2);
    assert.equal(refreshCount, 1);
    assert.equal(store.get('pulsecare_token'), 'fresh-acc');

    // Failed refresh clears session
    store.set('pulsecare_token', 'bad');
    store.set('pulsecare_refresh', 'dead-ref');
    globalThis.fetch = (async (url: unknown) => {
      if (String(url).endsWith('/auth/refresh')) {
        return new Response('Unauthorized', { status: 401 });
      }
      return new Response(JSON.stringify({ fieldErrors: [{ field: 'email', message: 'invalid' }] }), {
        status: 401,
      });
    }) as typeof fetch;
    await assert.rejects(() => profileApi.get(), /email: invalid/);
    assert.equal(store.has('pulsecare_token'), false);

    // Refresh returns 200 without accessToken + refresh fetch throws network error
    store.set('pulsecare_token', 'tok-no-acc');
    store.set('pulsecare_refresh', 'ref-no-acc');
    globalThis.fetch = (async (url: unknown) => {
      if (String(url).endsWith('/auth/refresh')) {
        return new Response(JSON.stringify({ data: {} }), { status: 200 });
      }
      return new Response(JSON.stringify({ message: 'Unauthorized' }), { status: 401 });
    }) as typeof fetch;
    await assert.rejects(() => profileApi.get(), /Unauthorized/);

    globalThis.fetch = (async (url: unknown) => {
      if (String(url).endsWith('/auth/refresh')) {
        throw new Error('refresh network err');
      }
      return new Response(JSON.stringify({ message: 'Unauthorized' }), { status: 401 });
    }) as typeof fetch;
    await assert.rejects(() => profileApi.get(), /Unauthorized/);

    // 401 with no refresh token stored
    store.set('pulsecare_token', 'tok-no-refresh');
    store.delete('pulsecare_refresh');
    globalThis.fetch = (async () => new Response(JSON.stringify({ message: 'No refresh' }), { status: 401 })) as typeof fetch;
    await assert.rejects(() => profileApi.get(), /No refresh/);

    // Refresh returns unwrapped JSON (no .data wrapper) + empty response body / null data
    store.set('pulsecare_token', 'tok-unwrap');
    store.set('pulsecare_refresh', 'ref-unwrap');
    globalThis.fetch = (async (url: unknown) => {
      if (String(url).endsWith('/auth/refresh')) {
        return new Response(JSON.stringify({ accessToken: 'unwrapped-acc' }), { status: 200 });
      }
      if (store.get('pulsecare_token') === 'tok-unwrap') {
        return new Response('', { status: 401 });
      }
      return new Response('', { status: 200 });
    }) as typeof fetch;
    const emptyOk = await profileApi.get();
    assert.deepEqual(emptyOk, {});
    assert.equal(store.get('pulsecare_token'), 'unwrapped-acc');

    // Response with explicit data: null returns raw json via ??
    globalThis.fetch = (async () => new Response(JSON.stringify({ data: null }), { status: 200 })) as typeof fetch;
    const nullData = await profileApi.get();
    assert.deepEqual(nullData, { data: null });

    // Logout without token, logout with token succeeding, logout with token & fetch throwing, plus checkHealth failure
    store.delete('pulsecare_token');
    await authApi.logout();
    store.set('pulsecare_token', 'tok-ok');
    globalThis.fetch = (async () => new Response('{}', { status: 200 })) as typeof fetch;
    await authApi.logout();
    store.set('pulsecare_token', 'tok-to-clear');
    globalThis.fetch = (async () => {
      throw new Error('offline');
    }) as typeof fetch;
    await authApi.logout();
    assert.equal(store.has('pulsecare_token'), false);
    assert.equal(await authApi.checkHealth(), false);
  });

  it('invokes all clinical, scheduling, admin, pharmacy, file, review, compliance, consultation, and payment endpoints', async () => {
    store.set('pulsecare_token', 'jwt-tok');

    await doctorsApi.list('Cardiology', 'h1');
    await doctorsApi.list();
    await doctorsApi.get('d1');
    await doctorsApi.slots('d1');

    await slotsApi.hold('s1', 300);
    await slotsApi.release('s1');
    await slotsApi.status('s1');

    await publicHospitalsApi.search({ q: 'Apollo', city: 'Mumbai', limit: 5 });
    await publicHospitalsApi.search();
    await publicHospitalsApi.get('h1');

    await hospitalsApi.search({ q: 'A', state: 'GJ', city: 'AMD', specialty: 'Cardio', limit: 10 });
    await hospitalsApi.search();
    await hospitalsApi.get('h1');
    await hospitalsApi.states();
    await hospitalsApi.cities('GJ');
    await hospitalsApi.cities();

    await profileApi.update({ fullName: 'Updated' });
    await triageApi.assess({
      chiefComplaint: 'Fever',
      symptoms: ['fever'],
      durationDays: 2,
      painLevel: 4,
      fever: true,
      chestPain: false,
      shortnessOfBreath: false,
    });

    await appointmentsApi.book({ doctorId: 'd1', slotId: 's1', consultationType: 'VIDEO' });
    await appointmentsApi.mine();
    await appointmentsApi.get('a1');
    await appointmentsApi.cancel('a1');
    await appointmentsApi.reschedule('a1', 's2');
    await appointmentsApi.bookFollowUp({ originalAppointmentId: 'a1', slotId: 's3', consultationType: 'IN_PERSON' });
    await appointmentsApi.doctorQueue('past');
    await appointmentsApi.doctorAction('a1', { action: 'ACCEPT' });
    await appointmentsApi.getPatientHistorySummary('a1');
    await appointmentsApi.checkIn('a1');
    await appointmentsApi.claim('a1');
    await appointmentsApi.release('a1');
    await appointmentsApi.activeWaitingRoom();

    await earlyInvitationsApi.mine();
    await earlyInvitationsApi.send('a1');
    await earlyInvitationsApi.accept('e1');
    await earlyInvitationsApi.decline('e1');

    await prescriptionsApi.create({ appointmentId: 'a1', items: [] });
    await prescriptionsApi.update('rx1', { items: [] });
    await prescriptionsApi.sign('rx1');
    await prescriptionsApi.voidRx('rx1', 'typo');
    await prescriptionsApi.deleteDraft('rx1');
    await prescriptionsApi.mine();
    await prescriptionsApi.listForAppointment('a1');
    await prescriptionsApi.get('rx1');
    assert.equal(prescriptionsApi.pdfUrl('rx1'), '/api/v1/prescriptions/rx1/pdf');

    await doctorProfileApi.me();
    await doctorProfileApi.update({ fullName: 'Dr. X' });
    await doctorProfileApi.resubmit();
    await doctorProfileApi.replaceSchedule([]);
    await doctorProfileApi.addSlot('2026-12-10T10:00:00Z');
    await doctorProfileApi.deleteSlot('s1');
    await doctorProfileApi.listLeaves();
    await doctorProfileApi.createLeave({ leaveDate: '2026-12-12', reason: 'Off' });
    await doctorProfileApi.deleteLeave('l1');

    await pharmacyApi.listByStatus('NEW');
    await pharmacyApi.get('o1');
    await pharmacyApi.dispense('o1');
    await pharmacyApi.pickup('o1');
    await pharmacyApi.cancel('o1', 'done');
    await pharmacyApi.cancel('o1');

    await patientOrdersApi.listMine();
    await patientOrdersApi.create('rx1');
    await patientOrdersApi.cancel('o1', 'changed mind');
    await patientOrdersApi.cancel('o1');

    await adminDoctorsApi.list('PENDING');
    await adminDoctorsApi.list('ALL');
    await adminDoctorsApi.approve('d1');
    await adminDoctorsApi.reject('d1', 'incomplete');
    await adminDoctorsApi.suspend('d1', 'audit');
    await adminDoctorsApi.reinstate('d1');

    await adminApi.getOverview();
    await adminApi.getAnalytics(12);
    await adminApi.getAppointments();
    await adminApi.getPayments();
    await adminApi.exportAppointmentsCsv({ from: '2026-01-01', to: '2026-12-31', status: 'BOOKED' });
    await adminApi.exportTransactionsCsv({ from: '2026-01-01', to: '2026-12-31', status: 'PAID' });
    await adminApi.exportTransactionsCsv({ status: 'ALL' });

    const blob = new Blob(['test'], { type: 'text/plain' }) as unknown as File;
    await filesApi.upload(blob, 'MRI', 't1', 'a1');
    await filesApi.myAttachments();
    await filesApi.getPatientAttachments('p1');
    await filesApi.deleteAttachment('f1');

    await reviewsApi.submit('a1', { rating: 5, comment: 'Great' });
    await reviewsApi.getForAppointment('a1');
    await reviewsApi.getForDoctor('d1');
    await reviewsApi.landing(4);

    await complianceApi.exportData();
    await complianceApi.deleteAccount();

    await consultationsApi.getSession('a1');
    await consultationsApi.start('a1');
    await consultationsApi.end('a1', { doctorNotes: 'Rest' });
    await consultationsApi.end('a1');
    await consultationsApi.sendSignal('a1', { type: 'OFFER', payload: '{}' });
    await consultationsApi.pollSignals('a1', 5);
    await consultationsApi.getDialogue('a1');

    await paymentsApi.createOrder({ amountPaise: 50000 });
    await paymentsApi.verify({ razorpayOrderId: 'o1', razorpayPaymentId: 'p1', razorpaySignature: 'sig' });
    assert.equal(paymentsApi.receiptPdfUrl('o1'), '/api/v1/payments/receipt/o1/pdf');
    assert.equal(paymentsApi.appointmentReceiptPdfUrl('a1'), '/api/v1/payments/receipt/appointment/a1/pdf');
    await paymentsApi.getNotificationAudit('o1');
    await paymentsApi.getGlobalAudit();
    await paymentsApi.getRefundPreview('a1', 24);
    await paymentsApi.getRefundPreview('a1');
    await paymentsApi.cancelAndRefund('a1', { reason: 'later' });
    await paymentsApi.cancelAndRefund('a1');
    await paymentsApi.getRefundStatus('a1');

    await pharmacyCommerceApi.getCategories();
    await pharmacyCommerceApi.getMedicines({ categoryId: 'c1', search: 'para', requiresPrescription: false, page: 0, size: 10 });
    await pharmacyCommerceApi.getMedicines();
    await pharmacyCommerceApi.getFeaturedMedicines();
    await pharmacyCommerceApi.getMedicine('m1');
    await pharmacyCommerceApi.getCart();
    await pharmacyCommerceApi.addToCart('m1', 2);
    await pharmacyCommerceApi.updateCartItem('ci1', 3);
    await pharmacyCommerceApi.removeCartItem('ci1');
    await pharmacyCommerceApi.clearCart();
    await pharmacyCommerceApi.createCheckoutOrder({
      deliveryName: 'Pat',
      deliveryPhone: '+919999999999',
      deliveryStreet: 'Main',
      deliveryCity: 'City',
      deliveryState: 'ST',
      deliveryPincode: '110001',
    });
    await pharmacyCommerceApi.verifyPayment({
      razorpayOrderId: 'o1',
      razorpayPaymentId: 'p1',
      razorpaySignature: 's1',
    });
    await pharmacyCommerceApi.getMyOrders();
    await pharmacyCommerceApi.getOrderDetails('o1');
    assert.equal(pharmacyCommerceApi.invoicePdfUrl('o1'), '/api/v1/pharmacy/me/orders/o1/invoice/pdf');
    assert.equal(pharmacyCommerceApi.invoicePdfPublicUrl('o1'), '/api/v1/payments/receipt/pharmacy/o1/pdf');

    await notificationsApi.markRead('n1');
    await notificationsApi.markAllRead();

    assert.ok(requests.length > 80);
  });

  it('covers aiAdvisorApi live success and offline fallback tiers, plus upload/export error branches', async () => {
    const liveAdvice = await aiAdvisorApi.getQueueAdvice({ doctor_name: 'Dr. A', queue: [] });
    assert.ok(liveAdvice);

    // Offline fallback across EMG, URG, and RTN queues
    globalThis.fetch = (async () => new Response('down', { status: 503 })) as typeof fetch;
    const emgAdvice = await aiAdvisorApi.getQueueAdvice({
      doctor_name: 'Dr. A',
      queue: [
        { id: '1', patient_id: 'P1', patient_name: 'Rtn', urgency: 'RTN' },
        { id: '2', patient_id: 'P2', patient_name: 'Emg', chief_complaint: 'Chest pain', urgency: 'EMG' },
      ],
    });
    assert.equal(emgAdvice.emergency_count, 1);
    assert.equal(emgAdvice.suggested_order_ids[0], '2');

    const urgAdvice = await aiAdvisorApi.getQueueAdvice({
      doctor_name: 'Dr. A',
      queue: [{ id: '1', patient_name: 'Urg', urgency: 'URGENT' }],
    });
    assert.equal(urgAdvice.urgent_count, 1);

    const rtnAdvice = await aiAdvisorApi.getQueueAdvice({
      doctor_name: 'Dr. A',
      queue: [
        { id: '1', patient_name: 'Rtn', urgency: 'ROUTINE' },
        { id: '2', patient_name: 'Unk', urgency: 'OTHER' },
        { id: '3', patient_name: 'Unk2', urgency: 'OTHER2' },
      ],
    });
    assert.equal(rtnAdvice.routine_count, 1);
    assert.equal(resolveApiBase(undefined), '/api');
    assert.equal(resolveApiBase('https://host.example/'), 'https://host.example/api');
    assert.equal(resolveApiBase('https://host.example/api/'), 'https://host.example/api');

    const emptyQueueAdvice = await aiAdvisorApi.getQueueAdvice({
      doctor_name: 'Dr. A',
      queue: undefined as unknown as [],
    });
    assert.equal(emptyQueueAdvice.routine_count, 0);

    // publicHospitalsApi missing .data fallback
    globalThis.fetch = (async () => new Response(JSON.stringify({}), { status: 200 })) as typeof fetch;
    assert.deepEqual(await publicHospitalsApi.search(), []);

    // Upload & export failures (JSON message, empty JSON, non-JSON)
    globalThis.fetch = (async () =>
      new Response(JSON.stringify({ message: 'Too large' }), { status: 413 })) as typeof fetch;
    await assert.rejects(() => filesApi.upload(new Blob(['x']) as unknown as File), /Too large/);
    await assert.rejects(() => adminApi.exportAppointmentsCsv(), /Too large/);
    globalThis.fetch = (async () => new Response(JSON.stringify({}), { status: 500 })) as typeof fetch;
    await assert.rejects(() => filesApi.upload(new Blob(['x']) as unknown as File), /File upload failed/);
    globalThis.fetch = (async () => new Response('not-json', { status: 500 })) as typeof fetch;
    await assert.rejects(() => filesApi.upload(new Blob(['x']) as unknown as File), /File upload failed/);
    await assert.rejects(() => adminApi.exportTransactionsCsv(), /CSV export failed/);
    await assert.rejects(() => complianceApi.exportData(), /Data export failed/);
  });
});
