import React, { useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { AnimatePresence, motion } from 'framer-motion';
import {
  Bell,
  BellRing,
  Calendar,
  CheckCheck,
  Clock,
  Info,
  Package,
  Video,
  X,
} from 'lucide-react';
import { useNotifications } from '../context/NotificationContext';
import type { NotificationType, UserNotification } from '../types';

const FONT = "'Space Grotesk', sans-serif";

function formatRelativeTime(iso: string): string {
  const diffSec = Math.max(0, Math.floor((Date.now() - new Date(iso).getTime()) / 1000));
  if (diffSec < 60) return 'Just now';
  const diffMin = Math.floor(diffSec / 60);
  if (diffMin < 60) return `${diffMin}m ago`;
  const diffHr = Math.floor(diffMin / 60);
  if (diffHr < 24) return `${diffHr}h ago`;
  const diffDays = Math.floor(diffHr / 24);
  if (diffDays < 7) return `${diffDays}d ago`;
  return new Date(iso).toLocaleDateString(undefined, { month: 'short', day: 'numeric' });
}

function getTypeMeta(type: NotificationType): {
  icon: React.ReactNode;
  bg: string;
  color: string;
} {
  switch (type) {
    case 'CALL_INVITATION':
      return { icon: <Video size={16} />, bg: '#fef2f2', color: '#dc2626' };
    case 'APPOINTMENT_REMINDER':
      return { icon: <Clock size={16} />, bg: '#fffbeb', color: '#d97706' };
    case 'EARLY_CONSULTATION_INVITATION':
      return { icon: <BellRing size={16} />, bg: '#fffbeb', color: '#b45309' };
    case 'QUEUE_UPDATED':
    case 'APPOINTMENT_UPDATE':
      return { icon: <Calendar size={16} />, bg: '#eaf6f2', color: '#0f766e' };
    case 'PHARMACY_DISPATCH':
      return { icon: <Package size={16} />, bg: '#eff6ff', color: '#2563eb' };
    case 'SYSTEM':
    default:
      return { icon: <Info size={16} />, bg: '#f1f5f9', color: '#475569' };
  }
}

export const NotificationDrawer: React.FC = () => {
  const navigate = useNavigate();
  const {
    notifications,
    unreadCount,
    loading,
    drawerOpen,
    setDrawerOpen,
    permission,
    requestBrowserPermission,
    markAsRead,
    markAllAsRead,
  } = useNotifications();

  useEffect(() => {
    if (!drawerOpen) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setDrawerOpen(false);
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [drawerOpen, setDrawerOpen]);

  const handleItemClick = async (n: UserNotification) => {
    if (!n.read) {
      await markAsRead(n.id);
    }
    setDrawerOpen(false);
    if (n.actionUrl) {
      navigate(n.actionUrl);
    }
  };

  return (
    <AnimatePresence>
      {drawerOpen && (
        <>
          {/* Backdrop */}
          <motion.div
            key="notif-backdrop"
            initial={{ opacity: 0 }}
            animate={{ opacity: 0.35 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.18 }}
            onClick={() => setDrawerOpen(false)}
            style={{
              position: 'fixed',
              inset: 0,
              backgroundColor: 'rgba(11, 63, 58, 0.5)',
              zIndex: 1100,
            }}
          />

          {/* Slide-over Drawer */}
          <motion.aside
            key="notif-drawer"
            initial={{ x: 420, opacity: 0.9 }}
            animate={{ x: 0, opacity: 1 }}
            exit={{ x: 420, opacity: 0.9 }}
            transition={{ type: 'spring', damping: 28, stiffness: 320 }}
            aria-label="Notifications"
            style={{
              position: 'fixed',
              top: 0,
              right: 0,
              bottom: 0,
              width: '410px',
              maxWidth: '100vw',
              backgroundColor: '#ffffff',
              borderLeft: '1px solid rgba(15, 23, 42, 0.09)',
              boxShadow: '-12px 0 36px rgba(15, 23, 42, 0.14)',
              zIndex: 1101,
              display: 'flex',
              flexDirection: 'column',
              fontFamily: FONT,
            }}
          >
            {/* Header */}
            <div
              style={{
                padding: '18px 20px',
                borderBottom: '1px solid rgba(15, 23, 42, 0.09)',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'space-between',
                backgroundColor: '#f8fafc',
                flexShrink: 0,
              }}
            >
              <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
                <div
                  style={{
                    width: '34px',
                    height: '34px',
                    borderRadius: '10px',
                    backgroundColor: '#eaf6f2',
                    color: '#0f766e',
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                  }}
                >
                  <Bell size={18} />
                </div>
                <div>
                  <div style={{ fontSize: '16px', fontWeight: 700, color: '#0b3f3a', display: 'flex', alignItems: 'center', gap: '8px' }}>
                    <span>Notifications</span>
                    {unreadCount > 0 && (
                      <span
                        style={{
                          fontSize: '11px',
                          fontWeight: 700,
                          padding: '2px 8px',
                          borderRadius: '9999px',
                          backgroundColor: '#ff6b5b',
                          color: '#ffffff',
                        }}
                      >
                        {unreadCount} new
                      </span>
                    )}
                  </div>
                  <div style={{ fontSize: '12px', color: '#52736d' }}>
                    Calls, appointments &amp; pharmacy updates
                  </div>
                </div>
              </div>

              <button
                type="button"
                onClick={() => setDrawerOpen(false)}
                aria-label="Close notifications"
                style={{
                  background: 'none',
                  border: 'none',
                  cursor: 'pointer',
                  color: '#52736d',
                  padding: '6px',
                  borderRadius: '8px',
                  display: 'flex',
                }}
              >
                <X size={18} />
              </button>
            </div>

            {/* Browser Opt-In Strip inside drawer when permission is default */}
            {permission === 'default' && (
              <div
                style={{
                  padding: '12px 20px',
                  backgroundColor: '#f8fafc',
                  borderBottom: '1px solid rgba(15, 23, 42, 0.09)',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'space-between',
                  gap: '12px',
                  flexShrink: 0,
                }}
              >
                <div style={{ display: 'flex', alignItems: 'center', gap: '8px', fontSize: '12px', color: '#0b3f3a' }}>
                  <BellRing size={16} color="#0f766e" style={{ flexShrink: 0 }} />
                  <span>Get desktop alerts when your doctor starts a video call.</span>
                </div>
                <button
                  type="button"
                  onClick={() => requestBrowserPermission()}
                  style={{
                    flexShrink: 0,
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
                  Enable
                </button>
              </div>
            )}

            {/* Toolbar */}
            {notifications.length > 0 && unreadCount > 0 && (
              <div
                style={{
                  padding: '8px 20px',
                  borderBottom: '1px solid rgba(15, 23, 42, 0.08)',
                  display: 'flex',
                  justifyContent: 'flex-end',
                  flexShrink: 0,
                }}
              >
                <button
                  type="button"
                  onClick={markAllAsRead}
                  style={{
                    display: 'inline-flex',
                    alignItems: 'center',
                    gap: '5px',
                    background: 'none',
                    border: 'none',
                    color: '#0f766e',
                    fontSize: '12px',
                    fontWeight: 600,
                    cursor: 'pointer',
                    padding: '4px 6px',
                    fontFamily: FONT,
                  }}
                >
                  <CheckCheck size={14} /> Mark all as read
                </button>
              </div>
            )}

            {/* List */}
            <div style={{ flex: 1, minHeight: 0, overflowY: 'auto', padding: '12px 16px', display: 'flex', flexDirection: 'column', gap: '8px' }}>
              {loading && notifications.length === 0 ? (
                <div style={{ textAlign: 'center', padding: '48px 16px', color: '#52736d', fontSize: '13px' }}>
                  Loading notifications…
                </div>
              ) : notifications.length === 0 ? (
                <div style={{ textAlign: 'center', padding: '56px 20px', color: '#52736d' }}>
                  <Bell size={36} color="#0f766e" style={{ margin: '0 auto 12px', opacity: 0.45 }} />
                  <div style={{ fontSize: '15px', fontWeight: 700, color: '#0b3f3a', marginBottom: '4px' }}>
                    You’re all caught up
                  </div>
                  <div style={{ fontSize: '13px', lineHeight: 1.5 }}>
                    Upcoming slots, doctor call alerts, and pharmacy updates will appear here.
                  </div>
                </div>
              ) : (
                notifications.map(n => {
                  const meta = getTypeMeta(n.type);
                  return (
                    <button
                      key={n.id}
                      type="button"
                      onClick={() => handleItemClick(n)}
                      style={{
                        width: '100%',
                        textAlign: 'left',
                        display: 'flex',
                        alignItems: 'flex-start',
                        gap: '12px',
                        padding: '12px 14px',
                        borderRadius: '14px',
                        border: n.read ? '1px solid #edf5f2' : '1px solid #b8dfd4',
                        backgroundColor: n.read ? '#ffffff' : '#f2fbf8',
                        cursor: 'pointer',
                        transition: 'background-color 140ms ease, border-color 140ms ease',
                        fontFamily: FONT,
                        position: 'relative',
                      }}
                    >
                      <div
                        style={{
                          width: '34px',
                          height: '34px',
                          borderRadius: '10px',
                          backgroundColor: meta.bg,
                          color: meta.color,
                          display: 'flex',
                          alignItems: 'center',
                          justifyContent: 'center',
                          flexShrink: 0,
                          marginTop: '2px',
                        }}
                      >
                        {meta.icon}
                      </div>

                      <div style={{ flex: 1, minWidth: 0 }}>
                        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: '8px' }}>
                          <span
                            style={{
                              fontSize: '13.5px',
                              fontWeight: n.read ? 600 : 700,
                              color: '#0b3f3a',
                            }}
                          >
                            {n.title}
                          </span>
                          {!n.read && (
                            <span
                              title="Unread"
                              style={{
                                width: '8px',
                                height: '8px',
                                borderRadius: '50%',
                                backgroundColor: '#0f766e',
                                flexShrink: 0,
                              }}
                            />
                          )}
                        </div>
                        <p
                          style={{
                            margin: '3px 0 6px',
                            fontSize: '12.5px',
                            color: '#52736d',
                            lineHeight: 1.45,
                          }}
                        >
                          {n.message}
                        </p>
                        <div style={{ fontSize: '11px', color: '#7fa19a', fontWeight: 500 }}>
                          {formatRelativeTime(n.createdAt)}
                        </div>
                      </div>
                    </button>
                  );
                })
              )}
            </div>
          </motion.aside>
        </>
      )}
    </AnimatePresence>
  );
};
