// @ts-nocheck
import React, { useState, useEffect, useRef } from 'react';

interface FeedbackModalProps {
  isOpen: boolean;
  messageId: string | number;
  initialRating: 'thumbs_up' | 'thumbs_down';
  onClose: () => void;
  onSubmit: (messageId: string | number, rating: 'thumbs_up' | 'thumbs_down', comment: string) => void;
}

export const FeedbackModal: React.FC<FeedbackModalProps> = ({
  isOpen,
  messageId,
  initialRating,
  onClose,
  onSubmit,
}) => {
  const [comment, setComment] = useState('');
  const dialogRef = useRef<HTMLDialogElement>(null);

  useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog) return;

    if (isOpen && !dialog.open) {
      setComment('');
      dialog.showModal();
    } else if (!isOpen && dialog.open) {
      dialog.close();
    }
  }, [isOpen]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onSubmit(messageId, initialRating, comment.trim());
    onClose();
  };

  return (
    <dialog
      ref={dialogRef}
      onClose={onClose}
      aria-labelledby={`feedback-title-${messageId}`}
      className="pc-feedback-dialog"
    >
      <div className="pc-feedback-body">
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 12 }}>
          <h3
            id={`feedback-title-${messageId}`}
            style={{ margin: 0, fontSize: 16, fontWeight: 700 }}
          >
            {initialRating === 'thumbs_up' ? 'What went well?' : 'How can we improve?'}
          </h3>
          <button
            type="button"
            onClick={onClose}
            className="pc-chat-icon-btn pc-chat-close-btn"
            aria-label="Close feedback dialog"
          >
            <svg width="15" height="15" fill="none" stroke="currentColor" strokeWidth="2.2" viewBox="0 0 24 24" aria-hidden="true">
              <path strokeLinecap="round" strokeLinejoin="round" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        <p style={{ margin: '0.5rem 0 0', fontSize: 12.5, color: 'var(--ink-body)' }}>
          Your feedback helps our clinical AI team keep responses safe, verified, and helpful.
        </p>

        <form onSubmit={handleSubmit}>
          <textarea
            value={comment}
            onChange={(e) => setComment(e.target.value)}
            placeholder={
              initialRating === 'thumbs_up'
                ? 'Optional: What was most helpful about this response?'
                : 'Optional: What was inaccurate or missing?'
            }
            rows={3}
            className="pc-feedback-textarea"
          />

          <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 8, marginTop: 14 }}>
            <button
              type="button"
              onClick={onClose}
              className="pc-chat-back-btn"
            >
              Skip
            </button>
            <button
              type="submit"
              className="pc-send-btn"
              style={{ minHeight: 38, padding: '0 1rem', borderRadius: 9999 }}
            >
              Submit Feedback
            </button>
          </div>
        </form>
      </div>
    </dialog>
  );
};
