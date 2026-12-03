import React, { useState, useEffect } from 'react';
import { useChatbot } from '../hooks/useChatbot';
import { ChatWindow } from './ChatWindow';
import '../chatbot.css';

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

      {(!isOpen || !isExpanded) && (
        <div className="pc-chat-launcher-wrap">
          <button
            type="button"
            onClick={() => setIsOpen((prev) => !prev)}
            className={`pc-chat-launcher ${isOpen ? 'pc-chat-launcher--open' : ''}`}
            aria-label={isOpen ? 'Close PulseCare AI Assistant' : 'Open PulseCare AI Assistant'}
            aria-expanded={isOpen}
          >
            <span className="pc-chat-launcher-icon" aria-hidden="true">
              {isOpen ? (
                <svg
                  width="16"
                  height="16"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth="2"
                  viewBox="0 0 24 24"
                >
                  <path strokeLinecap="round" strokeLinejoin="round" d="M6 18L18 6M6 6l12 12" />
                </svg>
              ) : (
                <svg
                  width="16"
                  height="16"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth="2"
                  viewBox="0 0 24 24"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    d="M3 12h3.5l2-5.5 3.5 11 2.5-5.5H21"
                  />
                </svg>
              )}
            </span>

            <span className="pc-chat-launcher-text">
              <span className="pc-chat-launcher-title">
                {isOpen ? 'Close' : 'Ask PulseCare'}
              </span>
              {!isOpen && (
                <span className="pc-chat-launcher-sub">Triage &amp; care</span>
              )}
            </span>
          </button>
        </div>
      )}
    </>
  );
};

export default ChatWidget;
