// @ts-nocheck
import { describe, it, beforeEach, afterEach } from 'node:test';
import assert from 'node:assert/strict';

import {
  sendMessageApi,
  streamMessageApi,
  submitFeedbackApi,
  clearSessionApi,
} from '../src/features/chatbot/api/chatbotApi.ts';
import {
  addPrescriptionToCart,
  downloadPdfBlob,
} from '../src/utils/pharmacyCartUtils.ts';

describe('chatbotApi HTTP & SSE client', () => {
  const realFetch = globalThis.fetch;

  afterEach(() => {
    globalThis.fetch = realFetch;
  });

  it('sendMessageApi sends auth header when provided and handles errors', async () => {
    let seenHeaders: Record<string, string> = {};
    globalThis.fetch = (async (_url: unknown, init?: RequestInit) => {
      seenHeaders = (init?.headers as Record<string, string>) ?? {};
      return new Response(
        JSON.stringify({
          session_id: 's1',
          message_id: 1,
          content: 'ok',
          info_badge: 'verified',
          citations: [],
          route: 'general',
          latency_ms: 10,
          is_emergency: false,
          suggested_actions: [],
        }),
        { status: 200 },
      );
    }) as typeof fetch;

    const ok = await sendMessageApi('hi', 's1', 'tok-1');
    assert.equal(ok.content, 'ok');
    assert.equal(seenHeaders['Authorization'], 'Bearer tok-1');

    globalThis.fetch = (async () =>
      new Response(JSON.stringify({ detail: 'Bad prompt' }), { status: 400 })) as typeof fetch;
    await assert.rejects(() => sendMessageApi('hi'), /Bad prompt/);

    globalThis.fetch = (async () =>
      new Response(JSON.stringify({ detail: '' }), { status: 500 })) as typeof fetch;
    await assert.rejects(() => sendMessageApi('hi'), /Server error: 500/);

    globalThis.fetch = (async () => new Response('not-json', { status: 502 })) as typeof fetch;
    await assert.rejects(() => sendMessageApi('hi'), /Request failed/);
  });

  it('streamMessageApi parses metadata, token, citations, done, malformed blocks, and errors', async () => {
    const encoder = new TextEncoder();
    const payload = [
      '   \n\n',
      'event: metadata\ndata: {"session_id":"s1","route":"general","info_badge":"general","is_emergency":false,"suggested_actions":[]}\n\n',
      'event: token\ndata: {"token":"Hello"}\n\n',
      'event: citations\ndata: [{"title":"T","section":"S"}]\n\n',
      'event: done\ndata: {"message_id":1,"latency_ms":5}\n\n',
      'event: token\ndata: {bad-json}\n\n',
      'no-event-block\n\n',
    ];
    let idx = 0;

    globalThis.fetch = (async () => ({
      ok: true,
      status: 200,
      body: {
        getReader: () => ({
          read: async () =>
            idx < payload.length
              ? { done: false, value: encoder.encode(payload[idx++]) }
              : { done: true, value: undefined },
        }),
      },
    })) as unknown as typeof fetch;

    const events: string[] = [];
    const origErr = console.error;
    console.error = () => {};
    try {
      await streamMessageApi('hi', null, 'tok', {
        onMetadata: () => events.push('meta'),
        onToken: (t) => events.push(`tok:${t}`),
        onCitations: () => events.push('cites'),
        onDone: () => events.push('done'),
        onError: () => events.push('err'),
      });
    } finally {
      console.error = origErr;
    }
    assert.deepEqual(events, ['meta', 'tok:Hello', 'cites', 'done']);

    // HTTP non-JSON error path + empty detail fallback + non-Error throw
    let caughtErr: Error | null = null;
    globalThis.fetch = (async () => new Response('not-json', { status: 502 })) as typeof fetch;
    await streamMessageApi('hi', 's1', undefined, {
      onMetadata: () => {},
      onToken: () => {},
      onCitations: () => {},
      onDone: () => {},
      onError: (e) => {
        caughtErr = e;
      },
    });
    assert.match((caughtErr as Error | null)?.message ?? '', /Streaming failed/);

    caughtErr = null;
    globalThis.fetch = (async () =>
      new Response(JSON.stringify({ detail: '' }), { status: 504 })) as typeof fetch;
    await streamMessageApi('hi', 's1', undefined, {
      onMetadata: () => {},
      onToken: () => {},
      onCitations: () => {},
      onDone: () => {},
      onError: (e) => {
        caughtErr = e;
      },
    });
    assert.match((caughtErr as Error | null)?.message ?? '', /HTTP Error 504/);

    caughtErr = null;
    globalThis.fetch = (async () => {
      throw 'raw string failure';
    }) as unknown as typeof fetch;
    await streamMessageApi('hi', 's1', undefined, {
      onMetadata: () => {},
      onToken: () => {},
      onCitations: () => {},
      onDone: () => {},
      onError: (e) => {
        caughtErr = e;
      },
    });
    assert.match((caughtErr as Error | null)?.message ?? '', /Streaming failed/);

    // HTTP JSON detail error path
    caughtErr = null;
    globalThis.fetch = (async () =>
      new Response(JSON.stringify({ detail: 'Stream denied' }), { status: 403 })) as typeof fetch;
    await streamMessageApi('hi', 's1', undefined, {
      onMetadata: () => {},
      onToken: () => {},
      onCitations: () => {},
      onDone: () => {},
      onError: (e) => {
        caughtErr = e;
      },
    });
    assert.match((caughtErr as Error | null)?.message ?? '', /Stream denied/);

    // Missing response body path
    caughtErr = null;
    globalThis.fetch = (async () => ({ ok: true, status: 200, body: null })) as unknown as typeof fetch;
    await streamMessageApi('hi', null, undefined, {
      onMetadata: () => {},
      onToken: () => {},
      onCitations: () => {},
      onDone: () => {},
      onError: (e) => {
        caughtErr = e;
      },
    });
    assert.match((caughtErr as Error | null)?.message ?? '', /missing/);
  });

  it('submitFeedbackApi and clearSessionApi dispatch expected methods and headers', async () => {
    const calls: Array<{ url: string; method?: string; auth?: string }> = [];
    globalThis.fetch = (async (url: unknown, init?: RequestInit) => {
      const h = (init?.headers as Record<string, string>) ?? {};
      calls.push({ url: String(url), method: init?.method, auth: h['Authorization'] });
      return new Response('{}', { status: 200 });
    }) as typeof fetch;

    await submitFeedbackApi({ message_id: 1, rating: 'thumbs_up' }, 't1');
    await submitFeedbackApi({ message_id: 2, rating: 'thumbs_down' });
    await clearSessionApi('sess-1', 't1');
    await clearSessionApi('sess-2');

    assert.equal(calls.length, 4);
    assert.equal(calls[0].method, 'POST');
    assert.equal(calls[0].auth, 'Bearer t1');
    assert.equal(calls[2].method, 'DELETE');
    assert.equal(calls[3].auth, undefined);
  });
});

describe('pharmacyCartUtils & animations', () => {
  const realFetch = globalThis.fetch;
  const origLocalStorage = (globalThis as Record<string, unknown>).localStorage;
  const origDoc = (globalThis as Record<string, unknown>).document;
  const origWin = (globalThis as Record<string, unknown>).window;
  const origIo = (globalThis as Record<string, unknown>).IntersectionObserver;
  const origCreateObjectUrl = URL.createObjectURL;
  const origRevokeObjectUrl = URL.revokeObjectURL;

  beforeEach(() => {
    (globalThis as Record<string, unknown>).localStorage = {
      getItem: () => 'jwt-token',
      setItem: () => {},
      removeItem: () => {},
    };
  });

  afterEach(() => {
    globalThis.fetch = realFetch;
    (globalThis as Record<string, unknown>).localStorage = origLocalStorage;
    (globalThis as Record<string, unknown>).document = origDoc;
    (globalThis as Record<string, unknown>).window = origWin;
    (globalThis as Record<string, unknown>).IntersectionObserver = origIo;
    URL.createObjectURL = origCreateObjectUrl;
    URL.revokeObjectURL = origRevokeObjectUrl;
  });

  it('addPrescriptionToCart handles empty, matched, out-of-stock, missing, and error items', async () => {
    const emptyWarnings = await addPrescriptionToCart({
      id: 'rx-0',
      appointmentId: 'a0',
      patientId: 'p0',
      doctorId: 'd0',
      status: 'SIGNED',
      items: [],
      createdAt: '',
    });
    assert.equal(emptyWarnings.length, 1);

    globalThis.fetch = (async (url: unknown, init?: RequestInit) => {
      const u = String(url);
      if (u.includes('search=Amoxicillin')) {
        return new Response(
          JSON.stringify({ data: { content: [{ id: 'm1', name: 'Amoxicillin', stockQuantity: 5 }] } }),
          { status: 200 },
        );
      }
      if (u.includes('search=Paracetamol')) {
        return new Response(
          JSON.stringify({ data: { content: [{ id: 'm2', name: 'Paracetamol 500', stockQuantity: 0 }] } }),
          { status: 200 },
        );
      }
      if (u.includes('search=MissingDrug')) {
        return new Response(JSON.stringify({ data: { content: [] } }), { status: 200 });
      }
      if (u.includes('search=ErrorDrug')) {
        throw new Error('network down');
      }
      if (u.includes('search=OpaqueErr')) {
        throw { code: 500 };
      }
      if (u.includes('/cart/items') && init?.method === 'POST') {
        return new Response(JSON.stringify({ data: { id: 'c1', items: [] } }), { status: 200 });
      }
      return new Response('{}', { status: 200 });
    }) as typeof fetch;

    const warnings = await addPrescriptionToCart({
      id: 'rx-1',
      appointmentId: 'a1',
      patientId: 'p1',
      doctorId: 'd1',
      status: 'SIGNED',
      createdAt: '',
      items: [
        { id: '1', drugName: 'Amoxicillin', dosage: '500mg', durationDays: 5, mealTiming: 'AFTER_MEAL' },
        { id: '2', drugName: 'Paracetamol', dosage: '500mg', durationDays: 3, mealTiming: 'ANY_TIME' },
        { id: '3', drugName: 'MissingDrug', dosage: '10mg', durationDays: 1, mealTiming: 'BEFORE_MEAL' },
        { id: '4', drugName: 'ErrorDrug', dosage: '10mg', durationDays: 1, mealTiming: 'BEFORE_MEAL' },
        { id: '5', drugName: 'OpaqueErr', dosage: '10mg', durationDays: 1, mealTiming: 'BEFORE_MEAL' },
      ],
    });
    assert.equal(warnings.length, 4);
    assert.match(warnings[0], /out of stock/);
    assert.match(warnings[1], /not found/);
    assert.match(warnings[2], /network down/);
    assert.match(warnings[3], /unknown error/);
  });

  it('downloadPdfBlob triggers download on OK response (with and without token) and throws on HTTP error', async () => {
    let clicked = false;
    let revoked = false;
    (globalThis as Record<string, unknown>).document = {
      createElement: () => ({ href: '', download: '', click: () => { clicked = true; } }),
      body: { appendChild: () => {}, removeChild: () => {} },
    };
    URL.createObjectURL = () => 'blob:mock';
    URL.revokeObjectURL = () => { revoked = true; };

    globalThis.fetch = (async () => new Response('PDF', { status: 200 })) as typeof fetch;
    await downloadPdfBlob('/api/receipt.pdf', 'receipt.pdf');
    assert.equal(clicked, true);
    await new Promise((r) => setTimeout(r, 230));
    assert.equal(revoked, true);

    (globalThis as Record<string, unknown>).localStorage = {
      getItem: () => null,
      setItem: () => {},
      removeItem: () => {},
    };
    await downloadPdfBlob('/api/receipt.pdf', 'receipt.pdf');

    globalThis.fetch = (async () => new Response('Forbidden', { status: 403 })) as typeof fetch;
    await assert.rejects(() => downloadPdfBlob('/api/receipt.pdf', 'receipt.pdf'), /status 403/);
  });

  it('initAnimations attaches click handlers, intersection observer, and handles reduced motion', async () => {
    const makeEl = (clickType: string) => {
      const listeners = new Map<string, () => void>();
      const classes = new Set<string>();
      return {
        dataset: { click: clickType },
        offsetWidth: 10,
        classList: {
          add: (c: string) => classes.add(c),
          remove: (c: string) => classes.delete(c),
          has: (c: string) => classes.has(c),
        },
        addEventListener: (ev: string, fn: () => void) => listeners.set(ev, fn),
        removeEventListener: () => {},
        trigger: (ev: string) => listeners.get(ev)?.(),
        classes,
      };
    };

    const btn = makeEl('shake');
    const invalidBtn = makeEl('unknown');
    const revealEl = makeEl('');
    let observedCb: ((entries: Array<{ isIntersecting: boolean; target: unknown }>) => void) | null = null;
    let unobserved = false;

    (globalThis as Record<string, unknown>).IntersectionObserver = class {
      constructor(cb: (entries: Array<{ isIntersecting: boolean; target: unknown }>) => void) {
        observedCb = cb;
      }
      observe() {}
      unobserve() {
        unobserved = true;
      }
    };

    (globalThis as Record<string, unknown>).document = {
      nodeType: 9,
      createElement: () => ({ style: { transform: '' } }),
      createElementNS: () => ({ style: { transform: '' } }),
      documentElement: { style: { transform: '' } },
      body: { style: {} },
      querySelectorAll: (sel: string) => (sel === '[data-click]' ? [btn, invalidBtn] : [revealEl]),
    };

    let reduceMotion = true;
    (globalThis as Record<string, unknown>).window = {
      document: (globalThis as Record<string, unknown>).document,
      matchMedia: () => ({ matches: reduceMotion }),
    };

    const { initAnimations } = await import('../src/animations.ts');

    initAnimations();
    btn.trigger('click');
    assert.equal(btn.classes.has('is-shaking'), true);
    btn.trigger('animationend');
    assert.equal(btn.classes.has('is-shaking'), false);
    observedCb?.([
      { isIntersecting: false, target: revealEl },
      { isIntersecting: true, target: revealEl },
    ]);
    assert.equal(unobserved, true);

    reduceMotion = false;
    initAnimations();
  });
});
