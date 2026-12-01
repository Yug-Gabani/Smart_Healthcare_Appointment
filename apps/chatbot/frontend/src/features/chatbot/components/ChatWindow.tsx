import React, { useState, useRef, useEffect } from 'react';
import { ChatMessage } from '../types/chatbot';
import { ChatMessageItem } from './ChatMessageItem';
import { QuickReplies } from './QuickReplies';

interface ChatWindowProps {
  messages: ChatMessage[];
  isLoading: boolean;
  isStreaming: boolean;
  error?: string | null;
  suggestedActions: string[];
  userName?: string | null;
  isAuthenticated?: boolean;
  isExpanded?: boolean;
  onToggleExpand?: () => void;
  onSendMessage: (text: string) => void;
  onFeedback: (messageId: string | number, rating: 'thumbs_up' | 'thumbs_down', comment?: string) => void;
  onClearHistory: () => void;
  onDismissError?: () => void;
  onClose: () => void;
}

export const ChatWindow: React.FC<ChatWindowProps> = ({
  messages,
  isLoading,
  isStreaming,
  error,
  suggestedActions,
  userName,
  isAuthenticated,
  isExpanded = false,
  onToggleExpand,
  onSendMessage,
  onFeedback,
  onClearHistory,
  onDismissError,
  onClose,
}) => {
  const [inputText, setInputText] = useState('');
  const [confirmClear, setConfirmClear] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLTextAreaElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isStreaming, isLoading, error, isExpanded]);

  useEffect(() => {
    inputRef.current?.focus();
  }, [isExpanded]);

  useEffect(() => {
    const el = inputRef.current;
    if (!el) return;
    el.style.height = 'auto';
    el.style.height = `${Math.min(el.scrollHeight, isExpanded ? 140 : 100)}px`;
  }, [inputText, isExpanded]);

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  const handleSend = () => {
    const trimmed = inputText.trim();
    if (!trimmed || isLoading || isStreaming) return;
    onSendMessage(trimmed);
    setInputText('');
    setConfirmClear(false);
  };

  const handleClearClick = () => {
    if (!confirmClear) {
      setConfirmClear(true);
      return;
    }
    onClearHistory();
    setConfirmClear(false);
  };

  const lastMessageId = messages.length > 0 ? messages[messages.length - 1].id : null;

  return (
    <div
      className={
        isExpanded
          ? 'fixed inset-0 z-50 flex flex-col w-screen h-[100dvh] bg-[#edf7f4] text-[#103f3b] font-sans overflow-hidden transition-all duration-200'
          : 'fixed bottom-[calc(4.75rem+env(safe-area-inset-bottom))] right-[max(1.25rem,env(safe-area-inset-right))] z-50 flex flex-col w-[min(400px,calc(100vw-2rem))] h-[min(600px,calc(100dvh-6.25rem))] bg-[#edf7f4] text-[#103f3b] font-sans rounded-[22px] border border-[#cfe4de] shadow-[0_20px_56px_rgba(16,63,59,0.22)] overflow-hidden transition-all duration-200'
      }
      role="region"
      aria-label={isExpanded ? 'PulseCare Full-Screen Healthcare Assistant' : 'PulseCare Healthcare Chat Widget'}
    >
      {/* Subtle mint radial atmosphere */}
      <div
        className="pointer-events-none absolute inset-x-0 top-0 h-64 bg-[radial-gradient(ellipse_at_top,_rgba(209,240,231,0.85)_0%,_transparent_72%)]"
        aria-hidden="true"
      />

      {/* Branded Header */}
      <header
        className={`relative z-10 shrink-0 bg-white/95 backdrop-blur-md border-b border-[#dcece7] shadow-[0_2px_14px_rgba(16,63,59,0.04)] ${
          isExpanded ? 'pt-[env(safe-area-inset-top)]' : ''
        }`}
      >
        <div
          className={`mx-auto flex items-center justify-between gap-2 ${
            isExpanded ? 'h-16 max-w-5xl px-3 sm:px-6' : 'h-14 px-3.5'
          }`}
        >
          {/* Left: Brand Identity */}
          <div className="flex items-center gap-2.5 min-w-0">
            <div className="relative shrink-0">
              <div
                className={`${
                  isExpanded ? 'w-9 h-9 sm:w-10 sm:h-10' : 'w-8 h-8'
                } rounded-full bg-[#0d7a70] flex items-center justify-center text-white shadow-sm`}
              >
                <svg
                  className={isExpanded ? 'w-5 h-5' : 'w-4 h-4'}
                  fill="none"
                  stroke="currentColor"
                  strokeWidth="2.2"
                  viewBox="0 0 24 24"
                  aria-hidden="true"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    d="M3 12h3.5l2-5.5 3.5 11 2.5-5.5H21"
                  />
                </svg>
              </div>
              <span
                className="absolute -bottom-0.5 -right-0.5 w-2.5 h-2.5 bg-[#f46a5c] border-2 border-white rounded-full"
                title="Online and active"
              />
            </div>

            <div className="min-w-0">
              <div className="flex items-center gap-1.5">
                <h1
                  className={`${
                    isExpanded ? 'text-[15px] sm:text-base' : 'text-sm'
                  } font-extrabold tracking-tight text-[#103f3b] leading-tight truncate`}
                >
                  pulsecare <span className="text-[#0d7a70]">AI</span>
                </h1>
                <span className="hidden sm:inline-flex items-center gap-1 rounded-full bg-[#e6f6f0] border border-[#bfe6d8] px-2 py-0.5 text-[10px] font-bold text-[#0d7a70]">
                  Verified
                </span>
              </div>
              <p className="text-[10.5px] font-medium text-[#5c7d77] truncate">
                Clinical Triage &amp; Care Intelligence
              </p>
            </div>
          </div>

          {/* Right: Session badge, Expand/Minimize, Clear, Close */}
          <div className="flex items-center gap-1.5 shrink-0">
            {isExpanded && (
              <span className="hidden md:inline-flex items-center gap-1.5 rounded-full bg-[#f4fbf8] border border-[#dcece7] px-3 py-1.5 text-[11px] font-semibold text-[#486963]">
                <span
                  className={`w-2 h-2 rounded-full ${
                    isAuthenticated ? 'bg-[#0d7a70]' : 'bg-[#83a39d]'
                  }`}
                />
                {userName ? userName : isAuthenticated ? 'Patient Session' : 'Guest Mode'}
              </span>
            )}

            {/* Expand / Minimize Toggle */}
            {onToggleExpand && (
              <button
                type="button"
                onClick={onToggleExpand}
                className="inline-flex items-center gap-1.5 rounded-full border border-[#cce3dc] bg-[#f4fbf8] px-2.5 py-1.5 min-h-[34px] text-[11px] font-semibold text-[#0d7a70] hover:bg-[#e3f4ee] hover:border-[#0d7a70]/45 transition focus:outline-none focus-visible:ring-2 focus-visible:ring-[#0d7a70]"
                title={isExpanded ? 'Minimize to compact widget' : 'Expand to full screen'}
                aria-label={isExpanded ? 'Minimize to compact widget' : 'Expand to full screen'}
              >
                {isExpanded ? (
                  <>
                    <svg className="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" strokeWidth="2.2" viewBox="0 0 24 24" aria-hidden="true">
                      <path strokeLinecap="round" strokeLinejoin="round" d="M9 9L4 4m0 0v4m0-4h4m7 5l5-5m0 0v4m0-4h-4M9 15l-5 5m0 0h4m-4 0v-4m11 0l5 5m0 0h-4m4 0v-4" />
                    </svg>
                    <span className="hidden sm:inline">Minimize</span>
                  </>
                ) : (
                  <svg className="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" strokeWidth="2.2" viewBox="0 0 24 24" aria-hidden="true">
                    <path strokeLinecap="round" strokeLinejoin="round" d="M4 8V4m0 0h4M4 4l5 5m11-5h-4m4 0v4m0-4l-5 5M4 16v4m0 0h4m-4 0l5-5m11 5h-4m4 0v-4m0 4l-5-5" />
                  </svg>
                )}
              </button>
            )}

            {confirmClear ? (
              <div className="inline-flex items-center gap-1 rounded-full border border-[#f5c2bc] bg-[#fff4f2] px-1.5 py-0.5">
                <button
                  type="button"
                  onClick={handleClearClick}
                  className="rounded-full bg-[#f46a5c] hover:bg-[#e35749] text-white px-2 py-0.5 text-[10px] font-bold transition"
                >
                  Clear
                </button>
                <button
                  type="button"
                  onClick={() => setConfirmClear(false)}
                  className="rounded-full px-1.5 py-0.5 text-[10px] font-semibold text-[#5c7d77] hover:text-[#103f3b] transition"
                >
                  Cancel
                </button>
              </div>
            ) : (
              <button
                type="button"
                onClick={handleClearClick}
                className="inline-flex items-center justify-center rounded-full border border-[#dcece7] bg-white w-8 h-8 text-[#476862] hover:border-[#f46a5c]/60 hover:text-[#d94a3c] hover:bg-[#fff6f5] transition focus:outline-none focus-visible:ring-2 focus-visible:ring-[#0d7a70]"
                title="Clear conversation history"
                aria-label="Clear conversation history"
              >
                <svg className="w-3.5 h-3.5" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24" aria-hidden="true">
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"
                  />
                </svg>
              </button>
            )}

            <button
              type="button"
              onClick={onClose}
              className="inline-flex items-center justify-center rounded-full border border-[#dcece7] bg-white w-8 h-8 text-[#476862] hover:bg-[#fff4f2] hover:border-[#f46a5c]/50 hover:text-[#e35749] transition focus:outline-none focus-visible:ring-2 focus-visible:ring-[#0d7a70]"
              title="Close PulseCare Assistant"
              aria-label="Close PulseCare Assistant"
            >
              <svg className="w-3.5 h-3.5" fill="none" stroke="currentColor" strokeWidth="2.3" viewBox="0 0 24 24" aria-hidden="true">
                <path strokeLinecap="round" strokeLinejoin="round" d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </div>
        </div>
      </header>

      {/* Scrollable Conversation Area */}
      <div className="relative z-10 flex-1 min-h-0 overflow-y-auto overscroll-contain scroll-pb-4">
        <div
          className={`mx-auto w-full ${
            isExpanded ? 'max-w-4xl px-3 sm:px-6 py-5 sm:py-7' : 'px-3.5 py-4'
          }`}
        >
          {isExpanded && (
            <div className="mb-5 rounded-2xl border border-[#dcece7] bg-white/90 px-4 py-3 shadow-[0_6px_22px_rgba(16,63,59,0.05)] flex flex-wrap items-center justify-between gap-2.5">
              <div className="flex items-center gap-2.5 min-w-0">
                <span className="inline-flex items-center gap-1 rounded-full bg-[#e6f6f0] border border-[#c3e6da] px-2.5 py-0.5 text-[10px] font-bold tracking-wide text-[#0d7a70] shrink-0">
                  ✓ VERIFIED BY DOCTORS
                </span>
                <p className="text-xs font-medium text-[#4e6f69]">
                  Describe symptoms, explore specialties, or check verified hospital &amp; medication guidance.
                </p>
              </div>
              <span className="inline-flex items-center gap-1.5 rounded-full bg-[#fff4f2] border border-[#fad2cc] px-2.5 py-1 text-[11px] font-bold text-[#d94a3c] shrink-0">
                <span className="w-1.5 h-1.5 rounded-full bg-[#f46a5c]" />
                Emergency? Call 112 / 911
              </span>
            </div>
          )}

          <div className="space-y-3.5">
            {messages.map((msg) => (
              <ChatMessageItem
                key={msg.id}
                message={msg}
                onFeedback={onFeedback}
                isStreaming={isStreaming && msg.id === lastMessageId}
              />
            ))}
          </div>

          {isLoading && !isStreaming && (
            <div className="mt-3.5 flex items-center gap-3 rounded-2xl border border-[#dcece7] bg-white px-4 py-2.5 shadow-[0_4px_16px_rgba(16,63,59,0.05)] max-w-sm">
              <div className="flex items-center gap-1.5" aria-hidden="true">
                <span className="w-2 h-2 rounded-full bg-[#0d7a70] animate-bounce" />
                <span className="w-2 h-2 rounded-full bg-[#0d7a70] animate-bounce [animation-delay:0.18s]" />
                <span className="w-2 h-2 rounded-full bg-[#0d7a70] animate-bounce [animation-delay:0.36s]" />
              </div>
              <span className="text-xs font-semibold text-[#4d6e68]">
                Consulting PulseCare clinical records...
              </span>
            </div>
          )}

          {error && (
            <div
              role="alert"
              className="mt-3.5 rounded-2xl border border-[#f5c2bc] bg-[#fff5f4] px-3.5 py-2.5 text-xs text-[#8f2d24] shadow-sm flex items-start justify-between gap-2.5"
            >
              <div className="flex items-start gap-2 min-w-0">
                <span className="mt-0.5 flex h-4 w-4 items-center justify-center rounded-full bg-[#f46a5c] text-white text-[10px] font-bold shrink-0">
                  !
                </span>
                <div>
                  <p className="font-bold text-[#7c231b]">Connection issue</p>
                  <p className="mt-0.5 leading-relaxed">{error}</p>
                </div>
              </div>
              {onDismissError && (
                <button
                  type="button"
                  onClick={onDismissError}
                  className="rounded-full px-2 py-0.5 text-[11px] font-semibold text-[#9a3127] hover:bg-[#ffe4df] transition shrink-0"
                >
                  Dismiss
                </button>
              )}
            </div>
          )}

          <div ref={messagesEndRef} className="h-2" />
        </div>
      </div>

      {/* Fixed Bottom Input & Suggested Actions Dock */}
      <footer
        className={`relative z-10 shrink-0 bg-white/95 backdrop-blur-md border-t border-[#dcece7] shadow-[0_-4px_24px_rgba(16,63,59,0.05)] ${
          isExpanded ? 'pb-[max(0.75rem,env(safe-area-inset-bottom))]' : 'pb-2.5'
        }`}
      >
        <div
          className={`mx-auto w-full ${
            isExpanded ? 'max-w-4xl px-3 sm:px-6 pt-2.5' : 'px-3 pt-2'
          }`}
        >
          <QuickReplies
            suggestions={suggestedActions}
            onSelect={(actionText) => onSendMessage(actionText)}
            disabled={isLoading || isStreaming}
          />

          <div className="mt-1.5 flex items-end gap-2 rounded-2xl border border-[#cbe2db] bg-[#f7fcfa] p-1.5 pl-3 transition focus-within:border-[#0d7a70] focus-within:bg-white focus-within:ring-4 focus-within:ring-[#0d7a70]/10">
            <textarea
              ref={inputRef}
              rows={1}
              value={inputText}
              onChange={(e) => setInputText(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Ask about doctors, symptoms, or medicines..."
              disabled={isLoading || isStreaming}
              className={`flex-1 min-w-0 bg-transparent ${
                isExpanded ? 'text-sm sm:text-[15px] py-1.5 max-h-[140px]' : 'text-xs sm:text-[13px] py-1.5 max-h-[100px]'
              } leading-relaxed resize-none text-[#103f3b] placeholder-[#789690] focus:outline-none disabled:opacity-60`}
              aria-label="Message Input"
            />

            <button
              type="button"
              onClick={handleSend}
              disabled={!inputText.trim() || isLoading || isStreaming}
              className="inline-flex items-center justify-center gap-1.5 rounded-xl bg-[#0d7a70] hover:bg-[#0a665d] active:scale-[0.98] disabled:opacity-40 disabled:cursor-not-allowed text-white font-semibold text-xs px-3 min-h-[38px] min-w-[38px] shadow-sm transition shrink-0 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#0d7a70]"
              aria-label="Send message"
            >
              {isExpanded && <span className="hidden sm:inline">Send</span>}
              <svg
                className="w-4 h-4"
                fill="none"
                stroke="currentColor"
                strokeWidth="2.4"
                viewBox="0 0 24 24"
                aria-hidden="true"
              >
                <path strokeLinecap="round" strokeLinejoin="round" d="M5 12h14m-6-6l6 6-6 6" />
              </svg>
            </button>
          </div>

          <p className="mt-1.5 text-center text-[10px] text-[#6d8c86] leading-snug px-1">
            PulseCare AI is for informational guidance only. In an emergency, call 112 (India) or 911 immediately.
          </p>
        </div>
      </footer>
    </div>
  );
};
