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
      className="m-auto w-[min(420px,calc(100vw-2rem))] rounded-3xl border border-[#dcece7] bg-white p-0 text-[#103f3b] shadow-[0_24px_60px_rgba(16,63,59,0.22)] backdrop:bg-[#103f3b]/35 backdrop:backdrop-blur-xs"
    >
      <div className="p-5 sm:p-6">
        <div className="flex items-start justify-between gap-3 mb-2">
          <div className="flex items-center gap-2.5">
            <span
              className={`flex h-9 w-9 items-center justify-center rounded-full text-sm font-bold shrink-0 ${
                initialRating === 'thumbs_up'
                  ? 'bg-[#e6f6f0] text-[#0d7a70]'
                  : 'bg-[#fff4f2] text-[#e35749]'
              }`}
              aria-hidden="true"
            >
              {initialRating === 'thumbs_up' ? '✓' : '!'}
            </span>
            <h3
              id={`feedback-title-${messageId}`}
              className="text-base font-extrabold tracking-tight text-[#103f3b]"
            >
              {initialRating === 'thumbs_up' ? 'What went well?' : 'How can we improve?'}
            </h3>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="inline-flex h-8 w-8 items-center justify-center rounded-full text-[#64827d] hover:bg-[#edf7f4] hover:text-[#103f3b] transition"
            aria-label="Close feedback dialog"
          >
            <svg className="w-4 h-4" fill="none" stroke="currentColor" strokeWidth="2.2" viewBox="0 0 24 24" aria-hidden="true">
              <path strokeLinecap="round" strokeLinejoin="round" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        <p className="text-xs leading-relaxed text-[#5c7d77] mb-4">
          Your feedback helps our clinical AI engineering team keep responses safe, verified, and helpful.
        </p>

        <form onSubmit={handleSubmit} className="space-y-4">
          <textarea
            value={comment}
            onChange={(e) => setComment(e.target.value)}
            placeholder={
              initialRating === 'thumbs_up'
                ? 'Optional: What was most helpful about this response?'
                : 'Optional: What was inaccurate or missing?'
            }
            rows={3}
            className="w-full text-xs sm:text-sm p-3 rounded-2xl border border-[#cbe2db] bg-[#f7fcfa] text-[#103f3b] placeholder-[#7d9c96] focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#0d7a70]/10 focus:border-[#0d7a70]"
          />

          <div className="flex items-center justify-end gap-2">
            <button
              type="button"
              onClick={onClose}
              className="rounded-full border border-[#dcece7] px-4 py-2 text-xs font-semibold text-[#53746e] hover:bg-[#f2faf7] transition"
            >
              Skip
            </button>
            <button
              type="submit"
              className="rounded-full bg-[#0d7a70] hover:bg-[#0a665d] px-4 py-2 text-xs font-bold text-white shadow-sm transition"
            >
              Submit Feedback
            </button>
          </div>
        </form>
      </div>
    </dialog>
  );
};
