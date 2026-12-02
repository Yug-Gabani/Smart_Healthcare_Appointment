import React, { useMemo, useState } from 'react';
import { ArrowLeft, Mail, CheckCircle2, AlertCircle, KeyRound, Lock, Eye, EyeOff, Zap } from 'lucide-react';
import { Link, useNavigate } from 'react-router-dom';
import { authApi } from '../services/api';
import { PageTransition } from '../motion/PageTransition';
import { WaveInput } from './WaveInput';
import { PasswordStrengthMeter } from './PasswordStrengthMeter';
import { validateStrongPassword } from '../utils/passwordValidator';

type ResetMode = 'otp' | 'instant';
type OtpStep = 'email' | 'verify' | 'password';

export const ForgotPasswordPage: React.FC = () => {
  const navigate = useNavigate();
  const [mode, setMode] = useState<ResetMode>('otp');
  const [otpStep, setOtpStep] = useState<OtpStep>('email');

  const [email, setEmail] = useState('');
  const [otp, setOtp] = useState('');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [showPassword, setShowPassword] = useState(false);

  const [loading, setLoading] = useState(false);
  const [doneMessage, setDoneMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  const passwordValidation = useMemo(() => {
    if (!password) return { ok: false, message: '' };
    const check = validateStrongPassword(password);
    if (!check.isValid) return { ok: false, message: check.message };
    if (confirmPassword && password !== confirmPassword) {
      return { ok: false, message: 'Passwords do not match.' };
    }
    return { ok: true, message: '' };
  }, [password, confirmPassword]);

  const switchMode = (nextMode: ResetMode) => {
    setMode(nextMode);
    setError(null);
    setPassword('');
    setConfirmPassword('');
  };

  const handleSendOtp = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!email.trim()) return;
    setLoading(true);
    setError(null);
    try {
      await authApi.requestPasswordOtp(email.trim());
      setOtpStep('verify');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not send OTP. Try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleVerifyOtp = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!otp.trim()) return;
    setLoading(true);
    setError(null);
    try {
      await authApi.verifyPasswordOtp(email.trim(), otp.trim());
      setOtpStep('password');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Invalid or expired OTP.');
    } finally {
      setLoading(false);
    }
  };

  const handleConfirmOtpReset = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!passwordValidation.ok || !confirmPassword) return;
    setLoading(true);
    setError(null);
    try {
      await authApi.confirmPasswordOtp(email.trim(), otp.trim(), password);
      await authApi.logout();
      setDoneMessage('Your password has been verified via OTP and updated. You can now sign in with your new password.');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not update password.');
    } finally {
      setLoading(false);
    }
  };

  const handleInstantReset = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!email.trim() || !passwordValidation.ok || !confirmPassword) return;
    setLoading(true);
    setError(null);
    try {
      await authApi.instantPasswordReset(email.trim(), password);
      await authApi.logout();
      setDoneMessage('Your password has been reset instantly. You can now sign in with your new password.');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not reset password.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <PageTransition>
      <div
        style={{
          minHeight: 'calc(100vh - 80px)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          padding: '48px 24px',
        }}
      >
        <div
          style={{
            width: '100%',
            maxWidth: 460,
            background: '#ffffff',
            border: '1px solid rgba(15, 23, 42, 0.09)',
            borderRadius: 16,
            padding: '36px 32px',
            boxShadow: '0 1px 2px rgba(15, 42, 40, 0.04)',
          }}
        >
          <Link
            to="/login"
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              gap: 6,
              fontSize: 13,
              fontWeight: 500,
              color: '#8aa39d',
              textDecoration: 'none',
              marginBottom: 20,
            }}
          >
            <ArrowLeft size={14} />
            Back to sign in
          </Link>

          {doneMessage ? (
            <div>
              <div
                style={{
                  width: 48,
                  height: 48,
                  borderRadius: 12,
                  background: '#ecfdf5',
                  color: '#047857',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  marginBottom: 20,
                }}
              >
                <CheckCircle2 size={24} />
              </div>
              <h1 style={{ fontSize: 22, fontWeight: 600, margin: '0 0 12px', color: '#0b3f3a' }}>
                Password updated
              </h1>
              <p style={{ fontSize: 14, lineHeight: 1.6, color: '#4c6360', margin: '0 0 24px' }}>
                {doneMessage}
              </p>
              <button
                type="button"
                onClick={() => navigate('/login')}
                style={{
                  width: '100%',
                  padding: '12px 16px',
                  background: '#0f766e',
                  color: '#ffffff',
                  border: 'none',
                  borderRadius: 10,
                  fontSize: 14,
                  fontWeight: 600,
                  cursor: 'pointer',
                }}
              >
                Return to sign in
              </button>
            </div>
          ) : (
            <>
              <h1 style={{ fontSize: 22, fontWeight: 600, margin: '0 0 6px', color: '#0b3f3a' }}>
                Reset your password
              </h1>
              <p style={{ fontSize: 13.5, lineHeight: 1.55, color: '#4c6360', margin: '0 0 18px' }}>
                Verify via a 6-digit OTP sent to your registered email, or use Instant Reset.
              </p>

              {/* Mode switcher */}
              <div
                style={{
                  display: 'grid',
                  gridTemplateColumns: '1fr 1fr',
                  gap: 6,
                  padding: 4,
                  background: '#f1f5f9',
                  borderRadius: 10,
                  marginBottom: 22,
                }}
              >
                <button
                  type="button"
                  onClick={() => switchMode('otp')}
                  style={{
                    padding: '9px 10px',
                    borderRadius: 8,
                    border: 'none',
                    fontSize: 13,
                    fontWeight: 600,
                    cursor: 'pointer',
                    display: 'inline-flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    gap: 6,
                    background: mode === 'otp' ? '#ffffff' : 'transparent',
                    color: mode === 'otp' ? '#0f766e' : '#64748b',
                    boxShadow: mode === 'otp' ? '0 1px 2px rgba(15, 42, 40, 0.08)' : 'none',
                  }}
                >
                  <Mail size={14} /> Email OTP
                </button>
                <button
                  type="button"
                  onClick={() => switchMode('instant')}
                  style={{
                    padding: '9px 10px',
                    borderRadius: 8,
                    border: 'none',
                    fontSize: 13,
                    fontWeight: 600,
                    cursor: 'pointer',
                    display: 'inline-flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    gap: 6,
                    background: mode === 'instant' ? '#ffffff' : 'transparent',
                    color: mode === 'instant' ? '#0f766e' : '#64748b',
                    boxShadow: mode === 'instant' ? '0 1px 2px rgba(15, 42, 40, 0.08)' : 'none',
                  }}
                >
                  <Zap size={14} /> Instant Reset
                </button>
              </div>

              {error && (
                <div
                  role="alert"
                  style={{
                    display: 'flex',
                    gap: 10,
                    alignItems: 'flex-start',
                    padding: '10px 12px',
                    background: '#fef2f2',
                    color: '#991b1b',
                    border: '1px solid #fecaca',
                    borderRadius: 10,
                    fontSize: 13,
                    lineHeight: 1.5,
                    marginBottom: 16,
                  }}
                >
                  <AlertCircle size={16} style={{ flexShrink: 0, marginTop: 1 }} />
                  <span>{error}</span>
                </div>
              )}

              {mode === 'otp' && otpStep === 'email' && (
                <form onSubmit={handleSendOtp}>
                  <div style={{ marginBottom: 18 }}>
                    <WaveInput
                      id="forgot-email-otp"
                      label="Registered email address"
                      type="email"
                      required
                      value={email}
                      onChange={setEmail}
                      icon={<Mail size={17} color="#0f766e" />}
                      disabled={loading}
                    />
                  </div>
                  <button
                    type="submit"
                    disabled={loading || !email.trim()}
                    style={{
                      width: '100%',
                      padding: '12px 16px',
                      background: loading || !email.trim() ? '#a7d4cd' : '#0f766e',
                      color: '#ffffff',
                      border: 'none',
                      borderRadius: 10,
                      fontSize: 14,
                      fontWeight: 600,
                      cursor: loading || !email.trim() ? 'default' : 'pointer',
                    }}
                  >
                    {loading ? 'Sending OTP…' : 'Send 6-digit OTP'}
                  </button>
                </form>
              )}

              {mode === 'otp' && otpStep === 'verify' && (
                <form onSubmit={handleVerifyOtp}>
                  <p style={{ fontSize: 13, color: '#4c6360', margin: '0 0 14px', lineHeight: 1.5 }}>
                    If <strong style={{ color: '#0b3f3a' }}>{email}</strong> is registered, a 6-digit OTP has been sent. Enter it below to verify.
                  </p>
                  <div style={{ marginBottom: 16 }}>
                    <WaveInput
                      id="forgot-otp-code"
                      label="6-digit OTP"
                      type="text"
                      required
                      value={otp}
                      onChange={val => setOtp(val.replace(/\D/g, '').slice(0, 6))}
                      icon={<KeyRound size={17} color="#0f766e" />}
                      disabled={loading}
                    />
                  </div>
                  <button
                    type="submit"
                    disabled={loading || otp.trim().length !== 6}
                    style={{
                      width: '100%',
                      padding: '12px 16px',
                      background: loading || otp.trim().length !== 6 ? '#a7d4cd' : '#0f766e',
                      color: '#ffffff',
                      border: 'none',
                      borderRadius: 10,
                      fontSize: 14,
                      fontWeight: 600,
                      cursor: loading || otp.trim().length !== 6 ? 'default' : 'pointer',
                      marginBottom: 10,
                    }}
                  >
                    {loading ? 'Verifying…' : 'Verify OTP'}
                  </button>
                  <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12.5 }}>
                    <button
                      type="button"
                      onClick={() => { setOtpStep('email'); setOtp(''); setError(null); }}
                      style={{ background: 'none', border: 'none', color: '#64748b', cursor: 'pointer', padding: 0 }}
                    >
                      Change email
                    </button>
                    <button
                      type="button"
                      onClick={handleSendOtp}
                      disabled={loading}
                      style={{ background: 'none', border: 'none', color: '#0f766e', fontWeight: 600, cursor: 'pointer', padding: 0 }}
                    >
                      Resend OTP
                    </button>
                  </div>
                </form>
              )}

              {mode === 'otp' && otpStep === 'password' && (
                <form onSubmit={handleConfirmOtpReset}>
                  <p style={{ fontSize: 13, color: '#047857', fontWeight: 600, margin: '0 0 14px' }}>
                    OTP verified for {email}. Set your new password below.
                  </p>
                  <div style={{ marginBottom: 14, position: 'relative' }}>
                    <WaveInput
                      id="otp-new-password"
                      label="New password"
                      type={showPassword ? 'text' : 'password'}
                      required
                      value={password}
                      onChange={setPassword}
                      icon={<Lock size={17} color="#0f766e" />}
                      disabled={loading}
                    />
                    <button
                      type="button"
                      onClick={() => setShowPassword(s => !s)}
                      aria-label={showPassword ? 'Hide password' : 'Show password'}
                      style={{
                        position: 'absolute', right: 12, top: 14,
                        background: 'none', border: 'none', color: '#64748b', cursor: 'pointer',
                      }}
                    >
                      {showPassword ? <EyeOff size={16} /> : <Eye size={16} />}
                    </button>
                  </div>
                  {password && (
                    <div style={{ marginBottom: 14 }}>
                      <PasswordStrengthMeter password={password} />
                    </div>
                  )}
                  <div style={{ marginBottom: 18 }}>
                    <WaveInput
                      id="otp-confirm-password"
                      label="Confirm new password"
                      type={showPassword ? 'text' : 'password'}
                      required
                      value={confirmPassword}
                      onChange={setConfirmPassword}
                      icon={<Lock size={17} color="#0f766e" />}
                      disabled={loading}
                    />
                    {passwordValidation.message && (
                      <div style={{ fontSize: 12, color: '#b91c1c', marginTop: 6 }}>
                        {passwordValidation.message}
                      </div>
                    )}
                  </div>
                  <button
                    type="submit"
                    disabled={loading || !passwordValidation.ok || !confirmPassword}
                    style={{
                      width: '100%',
                      padding: '12px 16px',
                      background: loading || !passwordValidation.ok || !confirmPassword ? '#a7d4cd' : '#0f766e',
                      color: '#ffffff',
                      border: 'none',
                      borderRadius: 10,
                      fontSize: 14,
                      fontWeight: 600,
                      cursor: loading || !passwordValidation.ok || !confirmPassword ? 'default' : 'pointer',
                    }}
                  >
                    {loading ? 'Updating…' : 'Update password'}
                  </button>
                </form>
              )}

              {mode === 'instant' && (
                <form onSubmit={handleInstantReset}>
                  <div style={{ marginBottom: 14 }}>
                    <WaveInput
                      id="instant-email"
                      label="Registered email address"
                      type="email"
                      required
                      value={email}
                      onChange={setEmail}
                      icon={<Mail size={17} color="#0f766e" />}
                      disabled={loading}
                    />
                  </div>
                  <div style={{ marginBottom: 14, position: 'relative' }}>
                    <WaveInput
                      id="instant-new-password"
                      label="New password"
                      type={showPassword ? 'text' : 'password'}
                      required
                      value={password}
                      onChange={setPassword}
                      icon={<Lock size={17} color="#0f766e" />}
                      disabled={loading}
                    />
                    <button
                      type="button"
                      onClick={() => setShowPassword(s => !s)}
                      aria-label={showPassword ? 'Hide password' : 'Show password'}
                      style={{
                        position: 'absolute', right: 12, top: 14,
                        background: 'none', border: 'none', color: '#64748b', cursor: 'pointer',
                      }}
                    >
                      {showPassword ? <EyeOff size={16} /> : <Eye size={16} />}
                    </button>
                  </div>
                  {password && (
                    <div style={{ marginBottom: 14 }}>
                      <PasswordStrengthMeter password={password} />
                    </div>
                  )}
                  <div style={{ marginBottom: 18 }}>
                    <WaveInput
                      id="instant-confirm-password"
                      label="Confirm new password"
                      type={showPassword ? 'text' : 'password'}
                      required
                      value={confirmPassword}
                      onChange={setConfirmPassword}
                      icon={<Lock size={17} color="#0f766e" />}
                      disabled={loading}
                    />
                    {passwordValidation.message && (
                      <div style={{ fontSize: 12, color: '#b91c1c', marginTop: 6 }}>
                        {passwordValidation.message}
                      </div>
                    )}
                  </div>
                  <button
                    type="submit"
                    disabled={loading || !email.trim() || !passwordValidation.ok || !confirmPassword}
                    style={{
                      width: '100%',
                      padding: '12px 16px',
                      background: loading || !email.trim() || !passwordValidation.ok || !confirmPassword ? '#a7d4cd' : '#0f766e',
                      color: '#ffffff',
                      border: 'none',
                      borderRadius: 10,
                      fontSize: 14,
                      fontWeight: 600,
                      cursor: loading || !email.trim() || !passwordValidation.ok || !confirmPassword ? 'default' : 'pointer',
                    }}
                  >
                    {loading ? 'Updating…' : 'Reset password instantly'}
                  </button>
                </form>
              )}
            </>
          )}
        </div>
      </div>
    </PageTransition>
  );
};
