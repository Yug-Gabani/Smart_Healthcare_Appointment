import { describe, it, beforeEach, afterEach } from 'node:test';
import assert from 'node:assert/strict';
import { gsap } from 'gsap';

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

  it('sendMessageApi sends auth header, JSON body, and handles errors', async () => {
    let seenCall: { url: string; method?: string; headers: Record<string, string>; body?: string } | null = null;
    globalThis.fetch = (async (url: unknown, init?: RequestInit) => {
      seenCall = {
        url: String(url),
        method: init?.method,
        headers: (init?.headers as Record<string, string>) ?? {},
        body: init?.body as string | undefined,
      };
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
    assert.equal(seenCall!.url, '/ai/chatbot/message');
    assert.equal(seenCall!.method, 'POST');
    assert.equal(seenCall!.headers['Content-Type'], 'application/json');
    assert.equal(seenCall!.headers['Authorization'], 'Bearer tok-1');
    assert.equal(seenCall!.body, JSON.stringify({ message: 'hi', session_id: 's1' }));

    await sendMessageApi('hello');
    assert.equal(seenCall!.headers['Authorization'], undefined);
    assert.equal(seenCall!.body, JSON.stringify({ message: 'hello', session_id: null }));

    globalThis.fetch = (async () =>
      new Response(JSON.stringify({ detail: 'Bad prompt' }), { status: 400 })) as typeof fetch;
    await assert.rejects(() => sendMessageApi('hi'), { message: 'Bad prompt' });

    globalThis.fetch = (async () =>
      new Response(JSON.stringify({ detail: '' }), { status: 500 })) as typeof fetch;
    await assert.rejects(() => sendMessageApi('hi'), { message: 'Server error: 500' });

    globalThis.fetch = (async () => new Response('not-json', { status: 502 })) as typeof fetch;
    await assert.rejects(() => sendMessageApi('hi'), { message: 'Request failed' });
  });

  it('streamMessageApi parses metadata, token, citations, done, malformed blocks, and errors', async () => {
    const encoder = new TextEncoder();
    const payload = [
      '   \n\n',
      'event: metadata\ndata: {"session_id":"s1","route":"general","info_badge":"general","is_emergency":false,"suggested_actions":["Book"]}\n\n',
      'event: token\ndata: {"token":"Hello"}\n\n',
      'event: citations\ndata: [{"title":"T","section":"S"}]\n\n',
      'event: done\ndata: {"message_id":1,"latency_ms":5}\n\n',
      'event: token\ndata: {bad-json}\n\n',
      'no-event-block\n\n',
    ];
    let idx = 0;
    let streamReq: { url: string; method?: string; headers: Record<string, string>; body?: string } | null = null;

    globalThis.fetch = (async (url: unknown, init?: RequestInit) => {
      streamReq = {
        url: String(url),
        method: init?.method,
        headers: (init?.headers as Record<string, string>) ?? {},
        body: init?.body as string | undefined,
      };
      return {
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
      };
    }) as unknown as typeof fetch;

    const events: unknown[] = [];
    const errorLogs: unknown[][] = [];
    const origErr = console.error;
    console.error = (...args: unknown[]) => {
      errorLogs.push(args);
    };
    try {
      await streamMessageApi('hi', null, 'tok', {
        onMetadata: (m) => events.push(['meta', m]),
        onToken: (t) => events.push(['tok', t]),
        onCitations: (c) => events.push(['cites', c]),
        onDone: (d) => events.push(['done', d]),
        onError: () => events.push(['err']),
      });
    } finally {
      console.error = origErr;
    }

    assert.equal(streamReq!.url, '/ai/chatbot/stream');
    assert.equal(streamReq!.method, 'POST');
    assert.equal(streamReq!.headers['Content-Type'], 'application/json');
    assert.equal(streamReq!.headers['Authorization'], 'Bearer tok');
    assert.equal(streamReq!.body, JSON.stringify({ message: 'hi', session_id: null }));
    assert.deepEqual(events, [
      ['meta', { session_id: 's1', route: 'general', info_badge: 'general', is_emergency: false, suggested_actions: ['Book'] }],
      ['tok', 'Hello'],
      ['cites', [{ title: 'T', section: 'S' }]],
      ['done', { message_id: 1, latency_ms: 5 }],
    ]);
    assert.equal(errorLogs.length, 1);
    assert.equal(errorLogs[0][0], 'SSE parse error:');

    // HTTP non-JSON error path + empty detail fallback + non-Error throw
    let caughtErr: Error | null = null;
    globalThis.fetch = (async (_u: unknown, init?: RequestInit) => {
      assert.equal((init?.headers as Record<string, string>)['Authorization'], undefined);
      assert.equal(init?.body, JSON.stringify({ message: 'hi', session_id: 's1' }));
      return new Response('not-json', { status: 502 });
    }) as typeof fetch;
    await streamMessageApi('hi', 's1', undefined, {
      onMetadata: () => {},
      onToken: () => {},
      onCitations: () => {},
      onDone: () => {},
      onError: (e) => {
        caughtErr = e;
      },
    });
    assert.equal((caughtErr as Error | null)?.message, 'Streaming failed');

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
    assert.equal((caughtErr as Error | null)?.message, 'HTTP Error 504');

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
    assert.equal((caughtErr as Error | null)?.message, 'Streaming failed');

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
    assert.equal((caughtErr as Error | null)?.message, 'Stream denied');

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
    assert.equal((caughtErr as Error | null)?.message, 'Response body is missing for streaming');
  });

  it('submitFeedbackApi and clearSessionApi dispatch expected URLs, methods, bodies, and headers', async () => {
    const calls: Array<{ url: string; method?: string; headers: Record<string, string>; body?: string }> = [];
    globalThis.fetch = (async (url: unknown, init?: RequestInit) => {
      calls.push({
        url: String(url),
        method: init?.method,
        headers: (init?.headers as Record<string, string>) ?? {},
        body: init?.body as string | undefined,
      });
      return new Response('{}', { status: 200 });
    }) as typeof fetch;

    await submitFeedbackApi({ message_id: 1, rating: 'thumbs_up' }, 't1');
    await submitFeedbackApi({ message_id: 2, rating: 'thumbs_down' });
    await clearSessionApi('sess-1', 't1');
    await clearSessionApi('sess-2');

    assert.deepEqual(calls, [
      {
        url: '/ai/chatbot/feedback',
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Authorization: 'Bearer t1' },
        body: JSON.stringify({ message_id: 1, rating: 'thumbs_up' }),
      },
      {
        url: '/ai/chatbot/feedback',
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message_id: 2, rating: 'thumbs_down' }),
      },
      {
        url: '/ai/chatbot/sessions/sess-1',
        method: 'DELETE',
        headers: { Authorization: 'Bearer t1' },
        body: undefined,
      },
      {
        url: '/ai/chatbot/sessions/sess-2',
        method: 'DELETE',
        headers: {},
        body: undefined,
      },
    ]);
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
  const origFromTo = gsap.fromTo;

  beforeEach(() => {
    (globalThis as Record<string, unknown>).localStorage = {
      getItem: (k: string) => (k === 'pulsecare_token' ? 'jwt-token' : null),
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
    gsap.fromTo = origFromTo;
  });

  it('addPrescriptionToCart handles empty, exact/fallback match, out-of-stock, missing, and error items', async () => {
    const emptyWarnings = await addPrescriptionToCart({
      id: 'rx-0',
      appointmentId: 'a0',
      patientId: 'p0',
      doctorId: 'd0',
      status: 'SIGNED',
      items: [],
      createdAt: '',
    });
    assert.deepEqual(emptyWarnings, ['This prescription does not contain any medications.']);

    const seenCalls: Array<{ url: string; method?: string; body?: string }> = [];
    globalThis.fetch = (async (url: unknown, init?: RequestInit) => {
      const u = String(url);
      seenCalls.push({ url: u, method: init?.method, body: init?.body as string | undefined });
      if (u.includes('search=Amoxicillin') && u.includes('size=5')) {
        return new Response(
          JSON.stringify({
            data: {
              content: [
                { id: 'm-other', name: 'Amoxicillin Syrup', stockQuantity: 10 },
                { id: 'm1', name: 'amoxicillin', stockQuantity: 5 },
              ],
            },
          }),
          { status: 200 },
        );
      }
      if (u.includes('search=Paracetamol') && u.includes('size=5')) {
        return new Response(
          JSON.stringify({ data: { content: [{ id: 'm2', name: 'Paracetamol 500', stockQuantity: 0 }] } }),
          { status: 200 },
        );
      }
      if (u.includes('search=MissingDrug') && u.includes('size=5')) {
        return new Response(JSON.stringify({ data: { content: [] } }), { status: 200 });
      }
      if (u.includes('search=ErrorDrug')) {
        throw new Error('network down');
      }
      if (u.includes('search=OpaqueErr')) {
        throw { code: 500 };
      }
      if (u === '/api/v1/pharmacy/cart/items' && init?.method === 'POST') {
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
    assert.deepEqual(warnings, [
      '"Paracetamol 500" — currently out of stock',
      '"MissingDrug" — not found in pharmacy catalogue',
      '"ErrorDrug" — could not be added (network down)',
      '"OpaqueErr" — could not be added (unknown error)',
    ]);
    assert.ok(
      seenCalls.some(
        (c) =>
          c.url === '/api/v1/pharmacy/cart/items' &&
          c.method === 'POST' &&
          c.body === JSON.stringify({ medicineId: 'm1', quantity: 1 }),
      ),
    );
  });

  it('downloadPdfBlob triggers download on OK response (with and without token) and throws on HTTP error', async () => {
    let clicked = false;
    let appended = false;
    let removed = false;
    let revokedUrl = '';
    const anchor = {
      href: '',
      download: '',
      click: () => {
        clicked = true;
      },
    };
    (globalThis as Record<string, unknown>).document = {
      createElement: (tag: string) => {
        assert.equal(tag, 'a');
        return anchor;
      },
      body: {
        appendChild: (el: unknown) => {
          assert.equal(el, anchor);
          appended = true;
        },
        removeChild: (el: unknown) => {
          assert.equal(el, anchor);
          removed = true;
        },
      },
    };
    URL.createObjectURL = () => 'blob:mock';
    URL.revokeObjectURL = (u: string) => {
      revokedUrl = u;
    };

    const seenHeaders: Array<Record<string, string>> = [];
    globalThis.fetch = (async (url: unknown, init?: RequestInit) => {
      assert.equal(url, '/api/receipt.pdf');
      seenHeaders.push((init?.headers as Record<string, string>) ?? {});
      return new Response('PDF', { status: 200 });
    }) as typeof fetch;
    await downloadPdfBlob('/api/receipt.pdf', 'receipt.pdf');
    assert.deepEqual(seenHeaders[0], { Authorization: 'Bearer jwt-token' });
    assert.equal(anchor.href, 'blob:mock');
    assert.equal(anchor.download, 'receipt.pdf');
    assert.equal(appended, true);
    assert.equal(clicked, true);
    assert.equal(removed, true);
    await new Promise((r) => setTimeout(r, 230));
    assert.equal(revokedUrl, 'blob:mock');

    (globalThis as Record<string, unknown>).localStorage = {
      getItem: () => null,
      setItem: () => {},
      removeItem: () => {},
    };
    await downloadPdfBlob('/api/receipt.pdf', 'receipt.pdf');
    assert.deepEqual(seenHeaders[1], {});

    globalThis.fetch = (async () => new Response('Forbidden', { status: 403 })) as typeof fetch;
    await assert.rejects(() => downloadPdfBlob('/api/receipt.pdf', 'receipt.pdf'), {
      message: 'Download failed with status 403',
    });
  });

  it('initAnimations attaches shake/bounce/breathe handlers, intersection observer, and handles reduced motion', async () => {
    const makeEl = (clickType: string) => {
      const listeners = new Map<string, () => void>();
      const classes = new Set<string>();
      const removedCalls: string[] = [];
      return {
        dataset: { click: clickType },
        offsetWidth: 10,
        classList: {
          add: (c: string) => classes.add(c),
          remove: (c: string) => {
            removedCalls.push(c);
            classes.delete(c);
          },
          has: (c: string) => classes.has(c),
        },
        addEventListener: (ev: string, fn: () => void) => listeners.set(ev, fn),
        removeEventListener: (ev: string, fn: () => void) => {
          removedCalls.push(`ev:${ev}:${typeof fn}`);
        },
        trigger: (ev: string) => listeners.get(ev)?.(),
        classes,
        removedCalls,
      };
    };

    const btnShake = makeEl('shake');
    const btnBounce = makeEl('bounce');
    const btnBreathe = makeEl('breathe');
    const invalidBtn = makeEl('unknown');
    const revealEl = makeEl('');
    let observedCb: ((entries: Array<{ isIntersecting: boolean; target: unknown }>) => void) | null = null;
    let observerOpts: unknown = null;
    const observedEls: unknown[] = [];
    const unobservedEls: unknown[] = [];

    (globalThis as Record<string, unknown>).IntersectionObserver = class {
      constructor(
        cb: (entries: Array<{ isIntersecting: boolean; target: unknown }>) => void,
        opts?: unknown,
      ) {
        observedCb = cb;
        observerOpts = opts;
      }
      observe(el: unknown) {
        observedEls.push(el);
      }
      unobserve(el: unknown) {
        unobservedEls.push(el);
      }
    };

    const queriedSelectors: string[] = [];
    (globalThis as Record<string, unknown>).document = {
      nodeType: 9,
      createElement: () => ({ style: { transform: '' } }),
      createElementNS: () => ({ style: { transform: '' } }),
      documentElement: { style: { transform: '' } },
      body: { style: {} },
      querySelectorAll: (sel: string) => {
        queriedSelectors.push(sel);
        return sel === '[data-click]' ? [btnShake, btnBounce, btnBreathe, invalidBtn] : [revealEl];
      },
    };

    let reduceMotion = true;
    const matchQueries: string[] = [];
    (globalThis as Record<string, unknown>).window = {
      document: (globalThis as Record<string, unknown>).document,
      matchMedia: (q: string) => {
        matchQueries.push(q);
        return { matches: reduceMotion };
      },
    };

    const gsapCalls: unknown[][] = [];
    gsap.fromTo = ((...args: unknown[]) => {
      gsapCalls.push(args);
      return {} as gsap.core.Tween;
    }) as typeof gsap.fromTo;

    const { initAnimations } = await import('../src/animations.ts');

    initAnimations();
    assert.deepEqual(matchQueries, ['(prefers-reduced-motion: reduce)']);
    assert.deepEqual(queriedSelectors, ['[data-click]', '[data-reveal]']);
    assert.deepEqual(observerOpts, { rootMargin: '0px 0px -15% 0px' });
    assert.deepEqual(observedEls, [revealEl]);
    assert.equal(gsapCalls.length, 0);

    btnShake.trigger('click');
    assert.equal(btnShake.classes.has('is-shaking'), true);
    assert.ok(btnShake.removedCalls.includes('is-shaking'));
    btnShake.trigger('animationend');
    assert.equal(btnShake.classes.has('is-shaking'), false);

    btnBounce.trigger('click');
    assert.equal(btnBounce.classes.has('is-bouncing'), true);
    btnBounce.trigger('animationend');
    assert.equal(btnBounce.classes.has('is-bouncing'), false);

    btnBreathe.trigger('click');
    assert.equal(btnBreathe.classes.has('is-breathing'), true);
    btnBreathe.trigger('animationend');
    assert.equal(btnBreathe.classes.has('is-breathing'), false);

    observedCb?.([{ isIntersecting: false, target: revealEl }]);
    assert.equal(revealEl.classes.has('is-visible'), false);
    assert.equal(unobservedEls.length, 0);

    observedCb?.([{ isIntersecting: true, target: revealEl }]);
    assert.equal(revealEl.classes.has('is-visible'), true);
    assert.deepEqual(unobservedEls, [revealEl]);

    reduceMotion = false;
    initAnimations();
    assert.equal(gsapCalls.length, 1);
    assert.deepEqual(gsapCalls[0], [
      '.stagger-card',
      { opacity: 0, y: 15 },
      { opacity: 1, y: 0, duration: 0.4, stagger: 0.08, ease: 'power2.out' },
    ]);
  });
});
