import React, { useState } from 'react';
import { ChatMessage } from '../types/chatbot';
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

function formatInlineMarkdown(raw: string, isUser: boolean): string {
  const escaped = escapeHtml(raw);
  const linkClass = isUser
    ? 'underline font-semibold text-white hover:text-teal-100'
    : 'text-[#0d7a70] underline font-semibold hover:text-[#095d55]';
  const codeClass = isUser
    ? 'rounded bg-white/15 px-1.5 py-0.5 text-[12px] font-mono'
    : 'rounded bg-[#eef7f4] text-[#0f3d38] px-1.5 py-0.5 text-[12px] font-mono border border-[#d7eae4]';

  let formatted = escaped.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  formatted = formatted.replace(/`([^`]+)`/g, `<code class="${codeClass}">$1</code>`);
  formatted = formatted.replace(/\[([^\]]+)\]\(([^)]+)\)/g, (_match, label: string, url: string) => {
    const trimmedUrl = url.trim();
    const isSafeUrl = /^(https?:\/\/|\/)/i.test(trimmedUrl);
    if (!isSafeUrl) return label;
    return `<a href="${trimmedUrl}" class="${linkClass}" target="_blank" rel="noopener noreferrer">${label}</a>`;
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
          <div key={idx} className="flex items-start gap-2 my-1 pl-1 text-[13.5px] sm:text-[14.5px] leading-relaxed">
            <span
              className={`mt-2 w-1.5 h-1.5 rounded-full shrink-0 ${
                isUser ? 'bg-teal-200' : 'bg-[#0d7a70]'
              }`}
              aria-hidden="true"
            />
            <span
              className="min-w-0 flex-1"
              dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(body, isUser) }}
            />
          </div>
        );
      }

      const numberedMatch = trimmed.match(/^(\d+\.)\s+(.+)$/);
      if (numberedMatch) {
        return (
          <div key={idx} className="flex items-start gap-2 my-1 pl-1 text-[13.5px] sm:text-[14.5px] leading-relaxed">
            <span
              className={`font-bold shrink-0 ${
                isUser ? 'text-teal-100' : 'text-[#0d7a70]'
              }`}
            >
              {numberedMatch[1]}
            </span>
            <span
              className="min-w-0 flex-1"
              dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(numberedMatch[2], isUser) }}
            />
          </div>
        );
      }

      if (trimmed.startsWith('### ') || trimmed.startsWith('## ')) {
        const headingText = trimmed.replace(/^#{2,3}\s*/, '');
        return (
          <h4
            key={idx}
            className={`text-sm sm:text-[15px] font-bold mt-2.5 mb-1 ${
              isUser ? 'text-white' : 'text-[#103f3b]'
            }`}
            dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(headingText, isUser) }}
          />
        );
      }

      if (trimmed === '---') {
        return (
          <hr
            key={idx}
            className={`my-2.5 ${isUser ? 'border-white/20' : 'border-[#e2efeb]'}`}
          />
        );
      }

      if (!trimmed) {
        return <div key={idx} className="h-2" />;
      }

      return (
        <p
          key={idx}
          className="my-1 leading-relaxed text-[13.5px] sm:text-[14.5px]"
          dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(line, isUser) }}
        />
      );
    });
  };

  return (
    <div className={`flex w-full ${isUser ? 'justify-end' : 'justify-start'}`}>
      <div
        className={`flex gap-2.5 sm:gap-3 max-w-[92%] sm:max-w-[82%] ${
          isUser ? 'flex-row-reverse' : 'flex-row'
        }`}
      >
        {/* Avatar */}
        <div
          className={`w-8 h-8 sm:w-9 sm:h-9 rounded-full flex items-center justify-center flex-shrink-0 text-xs font-bold shadow-sm mt-0.5 ${
            isUser
              ? 'bg-[#103f3b] text-white'
              : 'bg-[#0d7a70] text-white'
          }`}
          aria-hidden="true"
        >
          {isUser ? (
            'You'
          ) : (
            <svg
              className="w-4 h-4"
              fill="none"
              stroke="currentColor"
              strokeWidth="2.3"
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

        {/* Message Column */}
        <div className={`flex flex-col min-w-0 ${isUser ? 'items-end' : 'items-start'}`}>
          {!isUser && (
            <div className="flex flex-wrap items-center gap-2 mb-1.5 pl-0.5">
              <span className="text-xs font-bold text-[#103f3b]">
                PulseCare Assistant
              </span>

              <span
                className={`inline-flex items-center gap-1 text-[11px] px-2.5 py-0.5 rounded-full font-semibold ${
                  isVerified
                    ? 'bg-[#e6f6f0] text-[#0d7a70] border border-[#bfe6d8]'
                    : 'bg-[#f1f7f5] text-[#557770] border border-[#d6e7e2]'
                }`}
                title={
                  isVerified
                    ? 'Information verified from PulseCare clinical database or verified hospital guidelines'
                    : 'General educational guidance. Consult a doctor for personalized care.'
                }
              >
                {isVerified ? (
                  <>
                    <svg className="w-3 h-3 text-[#0d7a70]" fill="currentColor" viewBox="0 0 20 20" aria-hidden="true">
                      <path
                        fillRule="evenodd"
                        d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                        clipRule="evenodd"
                      />
                    </svg>
                    Verified Data
                  </>
                ) : (
                  <>
                    <svg className="w-3 h-3 text-[#557770]" fill="currentColor" viewBox="0 0 20 20" aria-hidden="true">
                      <path
                        fillRule="evenodd"
                        d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z"
                        clipRule="evenodd"
                      />
                    </svg>
                    General Info
                  </>
                )}
              </span>

              {message.is_emergency && (
                <span className="inline-flex items-center gap-1 rounded-full bg-[#fff4f2] border border-[#f5c2bc] px-2.5 py-0.5 text-[10px] font-bold text-[#d94a3c]">
                  <span className="w-1.5 h-1.5 rounded-full bg-[#f46a5c] animate-pulse" />
                  Urgent Safety Alert
                </span>
              )}
            </div>
          )}

          {/* Message Bubble / Card */}
          <div
            className={`w-full rounded-2xl transition-all ${
              isUser
                ? 'bg-[#0d7a70] text-white rounded-tr-sm px-4 py-3 shadow-[0_6px_18px_rgba(13,122,112,0.18)]'
                : 'bg-white border border-[#dcece7] text-[#174640] rounded-tl-sm px-4 py-3.5 sm:px-5 sm:py-4 shadow-[0_8px_26px_rgba(16,63,59,0.06)]'
            }`}
          >
            {!isUser && message.is_emergency && (
              <div className="mb-3 rounded-xl border border-[#f5c2bc] bg-[#fff5f3] px-3.5 py-2.5 text-xs text-[#8f2d24]">
                <div className="flex items-center gap-2 font-bold text-[#c93b2e]">
                  <span className="w-2 h-2 rounded-full bg-[#f46a5c] shrink-0" />
                  Immediate Medical Attention Recommended
                </div>
                <p className="mt-1 leading-relaxed text-[#7c352d]">
                  If this is a life-threatening emergency, please call <strong>112</strong> (India) or <strong>911</strong> or go to your nearest Emergency Department right away.
                </p>
              </div>
            )}

            <div className="break-words">
              {message.content ? (
                renderFormattedContent(message.content)
              ) : isStreaming ? (
                <div className="flex items-center gap-2 py-1 text-xs font-medium text-[#5c7d77]">
                  <span className="w-2 h-2 rounded-full bg-[#0d7a70] animate-pulse" />
                  <span>Preparing response...</span>
                </div>
              ) : null}

              {isStreaming && message.content && (
                <span
                  className="inline-block w-1.5 h-4 ml-1 align-middle bg-[#0d7a70] rounded-full animate-pulse"
                  aria-hidden="true"
                />
              )}
            </div>

            {!isUser && <CitationsList citations={message.citations} />}
          </div>

          {/* Timestamp & Feedback */}
          <div className="flex items-center gap-3 text-[11px] text-[#6d8c86] mt-1.5 px-1">
            <span>{message.timestamp}</span>
            {!isUser && !isStreaming && (
              <div className="flex items-center gap-1">
                <button
                  type="button"
                  onClick={() => handleFeedbackClick('thumbs_up')}
                  disabled={!!message.feedbackGiven}
                  className={`inline-flex items-center justify-center rounded-lg px-1.5 py-1 min-w-[30px] min-h-[30px] transition focus:outline-none focus-visible:ring-2 focus-visible:ring-[#0d7a70] ${
                    message.feedbackGiven === 'thumbs_up'
                      ? 'bg-[#e6f6f0] text-[#0d7a70]'
                      : 'text-[#6d8c86] hover:bg-[#e8f4f0] hover:text-[#0d7a70] disabled:opacity-50'
                  }`}
                  aria-label="Helpful response"
                  title="Helpful response"
                >
                  <svg className="w-3.5 h-3.5" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24" aria-hidden="true">
                    <path strokeLinecap="round" strokeLinejoin="round" d="M14 9V5a3 3 0 00-3-3l-4 9v11h11.28a2 2 0 002-1.7l1.38-9a2 2 0 00-2-2.3H14zM7 22H4a2 2 0 01-2-2v-7a2 2 0 012-2h3" />
                  </svg>
                </button>
                <button
                  type="button"
                  onClick={() => handleFeedbackClick('thumbs_down')}
                  disabled={!!message.feedbackGiven}
                  className={`inline-flex items-center justify-center rounded-lg px-1.5 py-1 min-w-[30px] min-h-[30px] transition focus:outline-none focus-visible:ring-2 focus-visible:ring-[#0d7a70] ${
                    message.feedbackGiven === 'thumbs_down'
                      ? 'bg-[#fff4f2] text-[#e35749]'
                      : 'text-[#6d8c86] hover:bg-[#fff4f2] hover:text-[#e35749] disabled:opacity-50'
                  }`}
                  aria-label="Inaccurate or unhelpful response"
                  title="Inaccurate or unhelpful response"
                >
                  <svg className="w-3.5 h-3.5" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24" aria-hidden="true">
                    <path strokeLinecap="round" strokeLinejoin="round" d="M10 15v4a3 3 0 003 3l4-9V2H5.72a2 2 0 00-2 1.7l-1.38 9a2 2 0 002 2.3H10zM17 2h2.67A2.31 2.31 0 0122 4v7a2.31 2.31 0 01-2.33 2H17" />
                  </svg>
                </button>
                {message.feedbackGiven && (
                  <span className="text-[11px] text-[#0d7a70] font-semibold ml-1">
                    Feedback saved
                  </span>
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
