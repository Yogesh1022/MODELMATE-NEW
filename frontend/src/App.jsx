import React, { Suspense, lazy } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { ThemeProvider } from 'next-themes';
import { AuthProvider, useAuth } from './contexts/AuthContext';
import LoadingSpinner from './components/LoadingSpinner';
import './App.css';

// Lazy load components for code splitting
const Login = lazy(() => import('./components/auth/Login'));
const Signup = lazy(() => import('./components/auth/Signup'));
const Dashboard = lazy(() => import('./components/dashboard/Dashboard')); // ✅ Main Dashboard
const DebugDashboard = lazy(() => import('./components/dashboard/DebugDashboard')); // ✅ Debug Dashboard
const PaperlyDashboard = lazy(() => import('./components/dashboard/PaperlyDashboard')); // ✅ Paperly Dashboard
const ProjectDataTest = lazy(() => import('./components/ProjectDataTest')); // ✅ Test component
const Landing = lazy(() => import('./components/Landing')); // ✅ Added Landing page

// Protected Route Component
const ProtectedRoute = ({ children }) => {
  const { isAuthenticated, isLoading } = useAuth();

  if (isLoading) {
    return <LoadingSpinner />;
  }

  return isAuthenticated ? children : <Navigate to="/login" replace />;
};

// Public Route Component (redirect to dashboard if already authenticated)
const PublicRoute = ({ children }) => {
  const { isAuthenticated, isLoading } = useAuth();

  if (isLoading) {
    return <LoadingSpinner />;
  }

  return isAuthenticated ? <Navigate to="/dashboard" replace /> : children;
};

// App Routes Component
const AppRoutes = () => {
  return (
    <Router>
      <div className="min-h-screen bg-background">
        <Suspense fallback={<LoadingSpinner />}>
          <Routes>
            {/* Landing Page (Default) */}
            <Route path="/" element={<Landing />} />

            {/* Public Routes */}
            <Route 
              path="/login" 
              element={
                <PublicRoute>
                  <Login />
                </PublicRoute>
              } 
            />
            <Route 
              path="/signup" 
              element={
                <PublicRoute>
                  <Signup />
                </PublicRoute>
              } 
            />
            
            {/* Protected Routes */}
            <Route 
              path="/dashboard" 
              element={
                <ProtectedRoute>
                  <DebugDashboard />
                </ProtectedRoute>
              } 
            />
            
            {/* Full Dashboard Route for testing */}
            <Route 
              path="/full-dashboard" 
              element={
                <ProtectedRoute>
                  <Dashboard />
                </ProtectedRoute>
              } 
            />
            
            {/* Paperly Dashboard Route */}
            <Route 
              path="/paperly" 
              element={
                <ProtectedRoute>
                  <PaperlyDashboard />
                </ProtectedRoute>
              } 
            />
            
            {/* Test Route for debugging (optional) */}
            <Route 
              path="/test" 
              element={
                <ProtectedRoute>
                  <ProjectDataTest />
                </ProtectedRoute>
              } 
            />
            
            {/* Catch-all redirect */}
            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        </Suspense>
      </div>
    </Router>
  );
};

function App() {
  return (
    <AuthProvider>
      <ThemeProvider attribute="class" defaultTheme="light" enableSystem>
        <AppRoutes />
      </ThemeProvider>
    </AuthProvider>
  );
}

export default App;
