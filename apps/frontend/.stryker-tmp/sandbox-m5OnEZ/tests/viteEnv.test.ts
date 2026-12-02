// @ts-nocheck
import { describe, it, afterEach } from 'node:test';
import assert from 'node:assert/strict';

describe('Vite import.meta.env resolution', () => {
  afterEach(() => {
    delete (globalThis as Record<string, unknown>).__TEST_VITE_ENV__;
  });

  it('resolves API and chatbot base URLs when Vite import.meta.env is populated', async () => {
    (globalThis as Record<string, unknown>).__TEST_VITE_ENV__ = {
      VITE_API_URL: 'https://api.example.com/',
      VITE_CHATBOT_API_URL: 'https://chat.example.com/',
    };

    const { resolveApiBase } = await import('../src/services/api.ts');
    const { resolveChatbotBase } = await import('../src/features/chatbot/api/chatbotApi.ts');

    assert.equal(resolveApiBase(undefined), '/api');
    assert.equal(resolveApiBase('https://api.example.com/'), 'https://api.example.com/api');
    assert.equal(resolveApiBase('https://api.example.com/api/'), 'https://api.example.com/api');
    assert.equal(resolveChatbotBase(undefined), '/ai/chatbot');
    assert.equal(resolveChatbotBase('https://chat.example.com/'), 'https://chat.example.com');
  });
});
