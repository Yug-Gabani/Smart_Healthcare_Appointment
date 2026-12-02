// @ts-nocheck
import React from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import { BellRing, X } from 'lucide-react';
import { useNotifications } from '../context/NotificationContext';
import type { User } from '../types';

const FONT = "'Space Grotesk', sans-serif";

export const NotificationOptInPrompt: React.FC<{ currentUser: User | null }> = ({ currentUser }) => {
  const { permission, promptDismissed, requestBrowserPermission, dismissPrompt } = useNotifications();

  const shouldShow =
    Boolean(currentUser) &&
    permission === 'default' &&
    !promptDismissed;

  return (
    <AnimatePresence>
      {shouldShow && (
        <motion.div
          initial={{ opacity: 0, y: 18 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: 18 }}
          transition={{ duration: 0.2 }}
          role="dialog"
          aria-label="Enable browser notifications"
          style={{
            position: 'fixed',
            bottom: '20px',
            right: '20px',
            zIndex: 950,
            maxWidth: '350px',
            backgroundColor: '#ffffff',
            border: '1px solid #cfe7e0',
            borderRadius: '16px',
            boxShadow: '0 14px 34px rgba(11, 63, 58, 0.16)',
            padding: '14px 16px',
            display: 'flex',
            alignItems: 'flex-start',
            gap: '12px',
            fontFamily: FONT,
          }}
        >
          <div
            style={{
              width: '36px',
              height: '36px',
              borderRadius: '10px',
              backgroundColor: '#eaf6f2',
              color: '#0f766e',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              flexShrink: 0,
            }}
          >
            <BellRing size={18} />
          </div>

          <div style={{ flex: 1, minWidth: 0 }}>
            <div style={{ fontSize: '13.5px', fontWeight: 700, color: '#0b3f3a', marginBottom: '3px' }}>
              Enable desktop alerts?
            </div>
            <p style={{ margin: '0 0 10px', fontSize: '12px', color: '#52736d', lineHeight: 1.45 }}>
              Never miss a doctor video call or pharmacy dispatch update—even when this tab is minimized.
            </p>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
              <button
                type="button"
                onClick={() => requestBrowserPermission()}
                style={{
                  padding: '6px 12px',
                  borderRadius: '8px',
                  border: 'none',
                  backgroundColor: '#0f766e',
                  color: '#ffffff',
                  fontSize: '12px',
                  fontWeight: 600,
                  cursor: 'pointer',
                  fontFamily: FONT,
                }}
              >
                Enable alerts
              </button>
              <button
                type="button"
                onClick={dismissPrompt}
                style={{
                  padding: '6px 10px',
                  borderRadius: '8px',
                  border: '1px solid #d9ece7',
                  backgroundColor: '#ffffff',
                  color: '#52736d',
                  fontSize: '12px',
                  fontWeight: 500,
                  cursor: 'pointer',
                  fontFamily: FONT,
                }}
              >
                Not now
              </button>
            </div>
          </div>

          <button
            type="button"
            onClick={dismissPrompt}
            aria-label="Dismiss notification prompt"
            style={{
              background: 'none',
              border: 'none',
              color: '#7fa19a',
              cursor: 'pointer',
              padding: '2px',
              display: 'flex',
            }}
          >
            <X size={15} />
          </button>
        </motion.div>
      )}
    </AnimatePresence>
  );
};
