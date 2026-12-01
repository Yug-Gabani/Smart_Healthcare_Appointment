import React, { useState, useEffect } from 'react';
import { useChatbot } from '../hooks/useChatbot';
import { ChatWindow } from './ChatWindow';

interface ChatWidgetProps {
  authToken?: string;
  initialOpen?: boolean;
  userName?: string | null;
}

export const ChatWidget: React.FC<ChatWidgetProps> = ({
  authToken,
  initialOpen = false,
  userName,
}) => {
  const [isOpen, setIsOpen] = useState(initialOpen);
  const [isExpanded, setIsExpanded] = useState(false);

  const {
    messages,
    isLoading,
    isStreaming,
    error,
    suggestedActions,
    sendMessage,
    giveFeedback,
    clearHistory,
    dismissError,
  } = useChatbot(authToken);

  // Escape minimizes full-screen back to compact, or closes compact widget
  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape' && isOpen) {
        if (isExpanded) {
          setIsExpanded(false);
        } else {
          setIsOpen(false);
        }
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [isOpen, isExpanded]);

  return (
    <>
      {/* Persistent Chat Window (Compact ~400x600px by default, Expandable to Full-Screen) */}
      {isOpen && (
        <ChatWindow
          messages={messages}
          isLoading={isLoading}
          isStreaming={isStreaming}
          error={error}
          suggestedActions={suggestedActions}
          userName={userName}
          isAuthenticated={Boolean(authToken)}
          isExpanded={isExpanded}
          onToggleExpand={() => setIsExpanded((prev) => !prev)}
          onSendMessage={sendMessage}
          onFeedback={giveFeedback}
          onClearHistory={clearHistory}
          onDismissError={dismissError}
          onClose={() => {
            setIsExpanded(false);
            setIsOpen(false);
          }}
        />
      )}

      {/* Floating Launcher Button at bottom-right */}
      {(!isOpen || !isExpanded) && (
        <div className="fixed bottom-[max(1.25rem,env(safe-area-inset-bottom))] right-[max(1.25rem,env(safe-area-inset-right))] z-40">
          <button
            type="button"
            onClick={() => setIsOpen((prev) => !prev)}
            className="group inline-flex items-center gap-2.5 rounded-full bg-[#0d7a70] hover:bg-[#0a665d] active:scale-[0.98] text-white pl-3 pr-3 sm:pr-4 py-2.5 min-h-[52px] min-w-[52px] shadow-[0_12px_32px_rgba(13,122,112,0.28)] border border-[#149185]/40 transition-all duration-200 focus:outline-none focus-visible:ring-4 focus-visible:ring-[#0d7a70]/35"
            aria-label={isOpen ? 'Close PulseCare AI Assistant' : 'Open PulseCare AI Assistant'}
            aria-expanded={isOpen}
          >
            <span className="relative flex h-8 w-8 items-center justify-center rounded-full bg-white/15 shrink-0">
              {isOpen ? (
                <svg
                  className="w-4 h-4 text-white"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth="2.4"
                  viewBox="0 0 24 24"
                  aria-hidden="true"
                >
                  <path strokeLinecap="round" strokeLinejoin="round" d="M6 18L18 6M6 6l12 12" />
                </svg>
              ) : (
                <svg
                  className="w-4 h-4 text-white"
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
              )}
              <span className="absolute -top-0.5 -right-0.5 flex h-2.5 w-2.5">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-[#f46a5c] opacity-75" />
                <span className="relative inline-flex rounded-full h-2.5 w-2.5 bg-[#f46a5c] border border-white" />
              </span>
            </span>

            <span className="hidden sm:flex flex-col items-start text-left pr-0.5">
              <span className="text-[13px] font-bold leading-tight tracking-tight">
                {isOpen ? 'Close Assistant' : 'Ask PulseCare AI'}
              </span>
              <span className="text-[10px] font-medium text-teal-100/90 leading-tight">
                Symptom check &amp; care
              </span>
            </span>
          </button>
        </div>
      )}
    </>
  );
};

export default ChatWidget;
