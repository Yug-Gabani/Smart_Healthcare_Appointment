import React, { useEffect } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { AlertCircle, AlertTriangle, Loader2, X } from 'lucide-react';
import { scaleIn } from '../motion/presets';

export interface ConfirmDialogProps {
  open: boolean;
  title: string;
  message: React.ReactNode;
  confirmLabel?: string;
  cancelLabel?: string;
  tone?: 'danger' | 'primary';
  loading?: boolean;
  onConfirm: () => void | Promise<void>;
  onCancel: () => void;
}

export const ConfirmDialog: React.FC<ConfirmDialogProps> = ({
  open,
  title,
  message,
  confirmLabel = 'Confirm',
  cancelLabel = 'Cancel',
  tone = 'danger',
  loading = false,
  onConfirm,
  onCancel,
}) => {
  useEffect(() => {
    if (!open || loading) return;
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onCancel();
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [open, loading, onCancel]);

  const isDanger = tone === 'danger';

  return (
    <AnimatePresence>
      {open && (
        <motion.div
          role="dialog"
          aria-modal="true"
          aria-labelledby="confirm-dialog-title"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          onClick={() => {
            if (!loading) onCancel();
          }}
          style={{
            position: 'fixed',
            inset: 0,
            zIndex: 1300,
            backgroundColor: 'rgba(15, 23, 42, 0.5)',
            backdropFilter: 'blur(4px)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            padding: '20px',
            overflowY: 'auto',
          }}
        >
          <motion.div
            variants={scaleIn}
            initial="initial"
            animate="animate"
            exit="exit"
            onClick={e => e.stopPropagation()}
            style={{
              width: '100%',
              maxWidth: '440px',
              maxHeight: '90dvh',
              overflowY: 'auto',
              margin: 'auto',
              backgroundColor: '#ffffff',
              borderRadius: '18px',
              border: '1px solid rgba(15, 23, 42, 0.09)',
              boxShadow: '0 20px 50px rgba(15, 23, 42, 0.18)',
              padding: '24px',
              boxSizing: 'border-box',
            }}
          >
            <div style={{ display: 'flex', alignItems: 'flex-start', gap: '14px' }}>
              <div
                style={{
                  width: '40px',
                  height: '40px',
                  borderRadius: '10px',
                  flexShrink: 0,
                  backgroundColor: isDanger ? '#fef2f2' : '#eaf6f2',
                  color: isDanger ? '#dc2626' : '#0f766e',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                }}
              >
                {isDanger ? <AlertTriangle size={20} /> : <AlertCircle size={20} />}
              </div>

              <div style={{ flex: 1, minWidth: 0 }}>
                <div style={{ display: 'flex', alignItems: 'flex-start', justifyContent: 'space-between', gap: '12px' }}>
                  <h3
                    id="confirm-dialog-title"
                    style={{
                      margin: 0,
                      fontSize: '17px',
                      fontWeight: 600,
                      color: '#0b3f3a',
                      lineHeight: 1.35,
                    }}
                  >
                    {title}
                  </h3>
                  <button
                    type="button"
                    onClick={onCancel}
                    disabled={loading}
                    aria-label="Close confirmation dialog"
                    style={{
                      background: 'none',
                      border: 'none',
                      padding: '4px',
                      margin: '-4px -4px 0 0',
                      color: '#64748b',
                      cursor: loading ? 'not-allowed' : 'pointer',
                      borderRadius: '6px',
                      display: 'inline-flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                    }}
                  >
                    <X size={18} />
                  </button>
                </div>

                <div
                  style={{
                    marginTop: '8px',
                    fontSize: '14px',
                    color: '#52736d',
                    lineHeight: 1.55,
                    wordBreak: 'break-word',
                  }}
                >
                  {message}
                </div>
              </div>
            </div>

            <div
              style={{
                display: 'flex',
                justifyContent: 'flex-end',
                gap: '10px',
                marginTop: '24px',
                flexWrap: 'wrap',
              }}
            >
              <button
                type="button"
                onClick={onCancel}
                disabled={loading}
                style={{
                  padding: '9px 16px',
                  borderRadius: '10px',
                  border: '1px solid rgba(15, 23, 42, 0.14)',
                  backgroundColor: '#ffffff',
                  color: '#334155',
                  fontSize: '13px',
                  fontWeight: 600,
                  cursor: loading ? 'not-allowed' : 'pointer',
                }}
              >
                {cancelLabel}
              </button>
              <button
                type="button"
                onClick={() => void onConfirm()}
                disabled={loading}
                style={{
                  padding: '9px 18px',
                  borderRadius: '10px',
                  border: 'none',
                  backgroundColor: isDanger ? '#dc2626' : '#0f766e',
                  color: '#ffffff',
                  fontSize: '13px',
                  fontWeight: 600,
                  cursor: loading ? 'wait' : 'pointer',
                  display: 'inline-flex',
                  alignItems: 'center',
                  gap: '6px',
                  opacity: loading ? 0.85 : 1,
                }}
              >
                {loading && <Loader2 size={14} className="animate-spin" />}
                {confirmLabel}
              </button>
            </div>
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );
};
