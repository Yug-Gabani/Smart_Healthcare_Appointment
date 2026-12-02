// @ts-nocheck
export async function load(url, context, nextLoad) {
  const result = await nextLoad(url, context);
  if (url.endsWith('/src/services/api.ts') || url.endsWith('/src/features/chatbot/api/chatbotApi.ts')) {
    const src = typeof result.source === 'string' ? result.source : Buffer.from(result.source).toString('utf8');
    // Keep line numbers identical (no newline added) so V8 merges coverage across all test workers.
    const injected = 'import.meta.env = (globalThis as Record<string, unknown>).__TEST_VITE_ENV__ as ImportMetaEnv; ' + src;
    return { ...result, source: injected };
  }
  return result;
}

