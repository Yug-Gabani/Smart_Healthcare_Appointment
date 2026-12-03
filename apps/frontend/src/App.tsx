import React, { useEffect, useState } from 'react';
import { Routes, Route, useNavigate, useLocation, Navigate } from 'react-router-dom';
import { Header } from './components/Header';
import { LandingPage } from './components/LandingPage';
import { PatientDashboard } from './components/PatientDashboard';
import { DoctorDashboard } from './components/DoctorDashboard';
import { DoctorPrescriptionsPage } from './components/DoctorPrescriptionsPage';
import { PatientTriageBooking } from './components/PatientTriageBooking';
import { MyAppointments } from './components/MyAppointments';
import { AppointmentDetail } from './components/AppointmentDetail';
import { MyPrescriptions } from './components/MyPrescriptions';
import { Hospitals } from './components/Hospitals';
import { HospitalDetail } from './components/HospitalDetail';
import { PatientProfile } from './components/PatientProfile';
import { DoctorProfile } from './components/DoctorProfile';
import { DoctorListingPage } from './components/DoctorListingPage';
import { AdminDashboard } from './components/AdminDashboard';
import { PharmacyDashboard } from './components/PharmacyDashboard';
import { PatientOrders } from './components/PatientOrders';
import { PharmacyStore } from './components/pharmacy/PharmacyStore';
import { PharmacyCartPage } from './components/pharmacy/PharmacyCartPage';
import { PharmacyCheckoutPage } from './components/pharmacy/PharmacyCheckoutPage';
import { PharmacyCustomerOrdersPage } from './components/pharmacy/PharmacyCustomerOrdersPage';
import { PatientHistoryPage } from './components/PatientHistoryPage';
import { PatientRecordsVault } from './components/PatientRecordsVault';
import { VideoConsultationRoom } from './components/VideoConsultationRoom';
import { AppointmentReminderBanner } from './components/AppointmentReminderBanner';
import { NotificationProvider } from './context/NotificationContext';
import { NotificationDrawer } from './components/NotificationDrawer';
import { NotificationOptInPrompt } from './components/NotificationOptInPrompt';
import { AuthPage } from './components/AuthPage';
import { ForgotPasswordPage } from './components/ForgotPasswordPage';
import { ResetPasswordPage } from './components/ResetPasswordPage';
import { ProtectedRoute } from './components/ProtectedRoute';
import { authApi } from './services/api';
import { ChatWidget } from './features/chatbot';
import type { User } from './types';

export const App: React.FC = () => {
  const navigate = useNavigate();
  const location = useLocation();

  const [currentUser, setCurrentUser] = useState<User | null>(
    () => authApi.getSavedAuth().user
  );
  const [sessionReady, setSessionReady] = useState<boolean>(false);

  // Validate the saved token against the backend on mount.
  useEffect(() => {
    const { token } = authApi.getSavedAuth();
    if (!token) {
      setSessionReady(true);
      return;
    }
    authApi
      .getMe()
      .then(user => setCurrentUser(user))
      .catch(() => {
        authApi.logout();
        setCurrentUser(null);
      })
      .finally(() => setSessionReady(true));
  }, []);

  const handleLoginSuccess = (user: User) => {
    setCurrentUser(user);
  };

  const handleLogout = () => {
    authApi.logout();
    setCurrentUser(null);
    navigate('/');
  };

  const handleGetCare = (targetOrSpecialty?: string) => {
    let target = '/book';
    if (typeof targetOrSpecialty === 'string' && targetOrSpecialty) {
      if (targetOrSpecialty.startsWith('/')) {
        target = targetOrSpecialty;
      } else {
        target = `/book?hotspot=${encodeURIComponent(targetOrSpecialty)}`;
      }
    }
    if (!currentUser) {
      navigate(`/login?next=${encodeURIComponent(target)}`);
      return;
    }
    if (currentUser.role === 'DOCTOR') {
      navigate('/doctor');
      return;
    }
    navigate(target);
  };

  const isAuthRoute =
    location.pathname === '/login' ||
    location.pathname === '/signup' ||
    location.pathname.startsWith('/auth/');
  const isConsultationRoute = location.pathname.startsWith('/consultation');

  return (
    <NotificationProvider currentUser={currentUser}>
      <div
        data-surface="warm"
        data-theme="light"
        style={{
          minHeight: '100vh',
          display: 'flex',
          flexDirection: 'column',
          backgroundColor: '#eaf6f2',
          color: '#0b3f3a',
          fontFamily: "'Space Grotesk', ui-sans-serif, system-ui, sans-serif",
        }}
      >
        {!isAuthRoute && !isConsultationRoute && (
          <>
            <AppointmentReminderBanner currentUser={currentUser} />
            <Header
              currentUser={currentUser}
              onOpenAuth={() => navigate('/login')}
              onOpenRegister={() => navigate('/signup')}
              onLogout={handleLogout}
              onGetCare={handleGetCare}
              onGoHome={() => navigate('/')}
            />
            <NotificationDrawer />
            <NotificationOptInPrompt currentUser={currentUser} />
          </>
        )}

      <main style={{ flex: 1, display: 'flex', flexDirection: 'column', width: '100%' }}>
        <Routes>
          {/* Root: dashboard for signed-in users, landing otherwise */}
          {/*
            Root route.
            Role-specific redirects only for workforce users (admin / pharmacist / doctor) whose
            whole job lives on their dashboard. Patients and unauthenticated visitors both see the
            same landing page — patients just get a "Welcome back" strip + full access to search,
            specialties, hospitals from one place (practo-style). The `/patient` dashboard URL still
            resolves for anyone who wants the drill-down view.
          */}
          <Route
            path="/"
            element={
              currentUser?.role === 'ADMIN' ? (
                <Navigate to="/admin" replace />
              ) : currentUser?.role === 'PHARMACIST' ? (
                <Navigate to="/pharmacy" replace />
              ) : currentUser?.role === 'DOCTOR' ? (
                <Navigate to="/doctor" replace />
              ) : (
                <LandingPage
                  onGetCare={handleGetCare}
                  onSelectDoctor={handleGetCare}
                  onBookSpecialty={handleGetCare}
                  onSignIn={() => navigate('/login')}
                />
              )
            }
          />

          <Route
            path="/login"
            element={<AuthPage onLoginSuccess={handleLoginSuccess} currentUser={currentUser} />}
          />
          <Route
            path="/signup"
            element={<AuthPage onLoginSuccess={handleLoginSuccess} currentUser={currentUser} />}
          />
          <Route path="/auth/forgot-password" element={<ForgotPasswordPage />} />
          <Route path="/auth/reset-password" element={<ResetPasswordPage />} />

          {/* Patient routes */}
          <Route path="/doctors" element={<DoctorListingPage />} />
          <Route
            path="/patient"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PATIENT']}>
                  <PatientDashboard currentUser={currentUser!} />
                </ProtectedRoute>
              ) : null
            }
          />
          <Route
            path="/book"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PATIENT']}>
                  <PatientTriageBooking currentUser={currentUser} />
                </ProtectedRoute>
              ) : null
            }
          />
          <Route
            path="/appointments"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PATIENT']}>
                  <MyAppointments />
                </ProtectedRoute>
              ) : null
            }
          />
          <Route
            path="/appointments/:id"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PATIENT']}>
                  <AppointmentDetail />
                </ProtectedRoute>
              ) : null
            }
          />
          <Route
            path="/prescriptions"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PATIENT']}>
                  <MyPrescriptions />
                </ProtectedRoute>
              ) : null
            }
          />
          <Route
            path="/patient/records"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PATIENT']}>
                  <PatientRecordsVault />
                </ProtectedRoute>
              ) : null
            }
          />
          <Route path="/records" element={<Navigate to="/patient/records" replace />} />
          <Route
            path="/hospitals"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PATIENT']}>
                  <Hospitals />
                </ProtectedRoute>
              ) : null
            }
          />
          <Route
            path="/hospitals/:id"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PATIENT']}>
                  <HospitalDetail />
                </ProtectedRoute>
              ) : null
            }
          />
          <Route
            path="/profile"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PATIENT']}>
                  <PatientProfile />
                </ProtectedRoute>
              ) : null
            }
          />
          <Route
            path="/history"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PATIENT']}>
                  <PatientHistoryPage />
                </ProtectedRoute>
              ) : null
            }
          />

          {/* Doctor routes */}
          <Route
            path="/doctor"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['DOCTOR']}>
                  <DoctorDashboard />
                </ProtectedRoute>
              ) : null
            }
          />
          <Route
            path="/doctor/profile"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['DOCTOR']}>
                  <DoctorProfile />
                </ProtectedRoute>
              ) : null
            }
          />
          <Route
            path="/doctor/prescriptions"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['DOCTOR']}>
                  <DoctorPrescriptionsPage />
                </ProtectedRoute>
              ) : null
            }
          />

          {/* Admin routes */}
          <Route
            path="/admin"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['ADMIN']}>
                  <AdminDashboard />
                </ProtectedRoute>
              ) : (
                <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', minHeight: '60vh', color: '#0f766e' }}>
                  <div className="animate-spin" style={{ width: 32, height: 32, border: '3px solid rgba(15, 23, 42, 0.12)', borderTopColor: '#0f766e', borderRadius: '50%' }} />
                </div>
              )
            }
          />
          <Route
            path="/admin/doctors"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['ADMIN']}>
                  <AdminDashboard defaultTab="DOCTORS" />
                </ProtectedRoute>
              ) : (
                <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', minHeight: '60vh', color: '#0f766e' }}>
                  <div className="animate-spin" style={{ width: 32, height: 32, border: '3px solid rgba(15, 23, 42, 0.12)', borderTopColor: '#0f766e', borderRadius: '50%' }} />
                </div>
              )
            }
          />

          {/* Pharmacist routes */}
          <Route
            path="/pharmacy"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PHARMACIST']}>
                  <PharmacyDashboard />
                </ProtectedRoute>
              ) : null
            }
          />

          {/* Pharmacy E-Commerce Store & Customer Flow */}
          <Route path="/store" element={<PharmacyStore />} />
          <Route path="/cart" element={<PharmacyCartPage />} />
          <Route
            path="/checkout"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PATIENT']}>
                  <PharmacyCheckoutPage />
                </ProtectedRoute>
              ) : null
            }
          />
          <Route
            path="/orders/pharmacy"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PATIENT']}>
                  <PharmacyCustomerOrdersPage />
                </ProtectedRoute>
              ) : null
            }
          />

          {/* Patient-side pharmacy orders */}
          <Route
            path="/orders"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PATIENT']}>
                  <PatientOrders />
                </ProtectedRoute>
              ) : null
            }
          />

          {/* Telehealth Video Consultation Room */}
          <Route
            path="/consultation/:appointmentId"
            element={
              sessionReady ? (
                <ProtectedRoute user={currentUser} roles={['PATIENT', 'DOCTOR']}>
                  <VideoConsultationRoom currentUser={currentUser} />
                </ProtectedRoute>
              ) : null
            }
          />

          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </main>
      {!isConsultationRoute && (
        <ChatWidget
          authToken={authApi.getSavedAuth().token ?? undefined}
          userName={currentUser?.fullName ?? null}
        />
      )}
      </div>
    </NotificationProvider>
  );
};

export default App;
