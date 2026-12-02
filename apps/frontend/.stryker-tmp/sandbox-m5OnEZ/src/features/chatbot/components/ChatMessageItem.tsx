// @ts-nocheck
import React, { useState } from 'react';
import type { ChatMessage } from '../types/chatbot';
import { CitationsList } from './CitationsList';
import { FeedbackModal } from './FeedbackModal';

interface ChatMessageItemProps {
  message: ChatMessage;
  onFeedback: (messageId: string | number, rating: 'thumbs_up' | 'thumbs_down', comment?: string) => void;
  isStreaming?: boolean;
}

function escapeHtml(text: string): string {
  return text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function formatInlineMarkdown(raw: string): string {
  const escaped = escapeHtml(raw);
  let formatted = escaped.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  formatted = formatted.replace(/`([^`]+)`/g, '<code class="pc-msg-code">$1</code>');
  formatted = formatted.replace(/\[([^\]]+)\]\(([^)]+)\)/g, (_match, label: string, url: string) => {
    const trimmedUrl = url.trim();
    const isSafeUrl = /^(https?:\/\/|\/)/i.test(trimmedUrl);
    if (!isSafeUrl) return label;
    return `<a href="${trimmedUrl}" class="pc-msg-link" target="_blank" rel="noopener noreferrer">${label}</a>`;
  });
  return formatted;
}

export const ChatMessageItem: React.FC<ChatMessageItemProps> = ({
  message,
  onFeedback,
  isStreaming = false,
}) => {
  const isUser = message.role === 'user';
  const [modalOpen, setModalOpen] = useState(false);
  const [selectedRating, setSelectedRating] = useState<'thumbs_up' | 'thumbs_down'>('thumbs_up');

  const handleFeedbackClick = (rating: 'thumbs_up' | 'thumbs_down') => {
    setSelectedRating(rating);
    setModalOpen(true);
  };

  const isVerified = message.info_badge === 'verified';

  const renderFormattedContent = (content: string) => {
    const lines = content.split('\n');
    return lines.map((line, idx) => {
      const trimmed = line.trim();

      if (trimmed.startsWith('• ') || trimmed.startsWith('- ') || trimmed.startsWith('* ')) {
        const body = trimmed.replace(/^[•\-*]\s*/, '');
        return (
          <div key={idx} className="pc-msg-list-item">
            <span className="pc-msg-bullet" aria-hidden="true" />
            <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(body) }} />
          </div>
        );
      }

      const numberedMatch = trimmed.match(/^(\d+\.)\s+(.+)$/);
      if (numberedMatch) {
        return (
          <div key={idx} className="pc-msg-list-item">
            <span className="pc-msg-num">{numberedMatch[1]}</span>
            <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(numberedMatch[2]) }} />
          </div>
        );
      }

      if (trimmed.startsWith('### ') || trimmed.startsWith('## ')) {
        const headingText = trimmed.replace(/^#{2,3}\s*/, '');
        return (
          <h4
            key={idx}
            className="pc-msg-h"
            dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(headingText) }}
          />
        );
      }

      if (trimmed === '---') {
        return <hr key={idx} className="pc-msg-hr" />;
      }

      if (!trimmed) {
        return <div key={idx} style={{ height: 6 }} />;
      }

      return (
        <p
          key={idx}
          className="pc-msg-p"
          dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(line) }}
        />
      );
    });
  };

  return (
    <div className={`pc-msg-row ${isUser ? 'pc-msg-row--user' : 'pc-msg-row--bot'}`}>
      <div className={`pc-msg-group ${isUser ? 'pc-msg-group--user' : ''}`}>
        <div
          className={`pc-msg-avatar ${isUser ? 'pc-msg-avatar--user' : 'pc-msg-avatar--bot'}`}
          aria-hidden="true"
        >
          {isUser ? (
            'You'
          ) : (
            <svg
              width="16"
              height="16"
              fill="none"
              stroke="currentColor"
              strokeWidth="2.2"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                d="M3 12h3.5l2-5.5 3.5 11 2.5-5.5H21"
              />
            </svg>
          )}
        </div>

        <div className={`pc-msg-col ${isUser ? 'pc-msg-col--user' : 'pc-msg-col--bot'}`}>
          {!isUser && (
            <div className="pc-msg-meta">
              <span className="pc-msg-sender">PulseCare Assistant</span>

              <span
                className={`pc-msg-badge ${
                  isVerified ? 'pc-msg-badge--verified' : 'pc-msg-badge--general'
                }`}
                title={
                  isVerified
                    ? 'Information verified from PulseCare clinical database or verified hospital guidelines'
                    : 'General educational guidance. Consult a doctor for personalized care.'
                }
              >
                {isVerified ? '✓ Verified Data' : 'General Info'}
              </span>

              {message.is_emergency && (
                <span className="pc-msg-badge pc-msg-badge--emergency">
                  Urgent Safety Alert
                </span>
              )}
            </div>
          )}

          <div
            className={`pc-msg-bubble ${isUser ? 'pc-msg-bubble--user' : 'pc-msg-bubble--bot'}`}
          >
            {!isUser && message.is_emergency && (
              <div className="pc-msg-emergency-box">
                <div className="pc-msg-emergency-title">
                  <span className="pc-chat-emergency-dot" />
                  Immediate Medical Attention Recommended
                </div>
                <p style={{ margin: '0.3rem 0 0' }}>
                  If this is a life-threatening emergency, please call <strong>911</strong> or go to your nearest Emergency Department right away.
                </p>
              </div>
            )}

            <div>
              {message.content ? (
                renderFormattedContent(message.content)
              ) : isStreaming ? (
                <span style={{ fontSize: 12.5, color: 'var(--ink-body)' }}>
                  Preparing response...
                </span>
              ) : null}

              {isStreaming && message.content && (
                <span className="pc-stream-cursor" aria-hidden="true" />
              )}
            </div>

            {!isUser && <CitationsList citations={message.citations} />}
          </div>

          <div className="pc-msg-footer">
            <span>{message.timestamp}</span>
            {!isUser && !isStreaming && (
              <div style={{ display: 'flex', alignItems: 'center', gap: 4 }}>
                <button
                  type="button"
                  onClick={() => handleFeedbackClick('thumbs_up')}
                  disabled={!!message.feedbackGiven}
                  className={`pc-msg-feedback-btn ${
                    message.feedbackGiven === 'thumbs_up' ? 'pc-msg-feedback-btn--active-up' : ''
                  }`}
                  aria-label="Helpful response"
                  title="Helpful response"
                >
                  <svg width="14" height="14" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24" aria-hidden="true">
                    <path strokeLinecap="round" strokeLinejoin="round" d="M14 9V5a3 3 0 00-3-3l-4 9v11h11.28a2 2 0 002-1.7l1.38-9a2 2 0 00-2-2.3H14zM7 22H4a2 2 0 01-2-2v-7a2 2 0 012-2h3" />
                  </svg>
                </button>
                <button
                  type="button"
                  onClick={() => handleFeedbackClick('thumbs_down')}
                  disabled={!!message.feedbackGiven}
                  className={`pc-msg-feedback-btn pc-msg-feedback-btn--down ${
                    message.feedbackGiven === 'thumbs_down' ? 'pc-msg-feedback-btn--active-down' : ''
                  }`}
                  aria-label="Inaccurate or unhelpful response"
                  title="Inaccurate or unhelpful response"
                >
                  <svg width="14" height="14" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24" aria-hidden="true">
                    <path strokeLinecap="round" strokeLinejoin="round" d="M10 15v4a3 3 0 003 3l4-9V2H5.72a2 2 0 00-2 1.7l-1.38 9a2 2 0 002 2.3H10zM17 2h2.67A2.31 2.31 0 0122 4v7a2.31 2.31 0 01-2.33 2H17" />
                  </svg>
                </button>
                {message.feedbackGiven && (
                  <span style={{ color: 'var(--primary)', fontWeight: 600 }}>Feedback saved</span>
                )}
              </div>
            )}
          </div>
        </div>
      </div>

      <FeedbackModal
        isOpen={modalOpen}
        messageId={message.id}
        initialRating={selectedRating}
        onClose={() => setModalOpen(false)}
        onSubmit={(mid, rating, comment) => onFeedback(mid, rating, comment)}
      />
    </div>
  );
};
