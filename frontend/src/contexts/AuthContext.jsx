import React, { createContext, useContext, useReducer, useEffect } from 'react';
import { AuthService } from '@/lib/auth';

// Auth context
const AuthContext = createContext();

// Auth action types
const AUTH_ACTIONS = {
  LOGIN_START: 'LOGIN_START',
  LOGIN_SUCCESS: 'LOGIN_SUCCESS',
  LOGIN_FAILURE: 'LOGIN_FAILURE',
  LOGOUT: 'LOGOUT',
  REFRESH_TOKEN_START: 'REFRESH_TOKEN_START',
  REFRESH_TOKEN_SUCCESS: 'REFRESH_TOKEN_SUCCESS',
  REFRESH_TOKEN_FAILURE: 'REFRESH_TOKEN_FAILURE',
  SET_USER: 'SET_USER',
  SET_LOADING: 'SET_LOADING',
};

// Token refresh timer
let refreshTimer = null;

// Initial state
const initialState = {
  user: null,
  isAuthenticated: false,
  isLoading: true,
  error: null,
  token: null,
};

// Auth reducer
function authReducer(state, action) {
  console.log('AuthReducer: Action dispatched', action.type, action.payload);
  switch (action.type) {
    case AUTH_ACTIONS.LOGIN_START:
      return {
        ...state,
        isLoading: true,
        error: null,
      };

    case AUTH_ACTIONS.LOGIN_SUCCESS:
      console.log('AuthReducer: Setting authenticated state to true');
      return {
        ...state,
        user: action.payload.user,
        token: action.payload.token,
        isAuthenticated: true,
        isLoading: false,
        error: null,
      };

    case AUTH_ACTIONS.LOGIN_FAILURE:
      return {
        ...state,
        user: null,
        token: null,
        isAuthenticated: false,
        isLoading: false,
        error: action.payload,
      };

    case AUTH_ACTIONS.LOGOUT:
      return {
        ...state,
        user: null,
        token: null,
        isAuthenticated: false,
        isLoading: false,
        error: null,
      };

    case AUTH_ACTIONS.REFRESH_TOKEN:
      return {
        ...state,
        token: action.payload.token,
        user: action.payload.user,
      };

    case AUTH_ACTIONS.SET_USER:
      return {
        ...state,
        user: action.payload,
        isAuthenticated: !!action.payload,
      };

    case AUTH_ACTIONS.SET_LOADING:
      return {
        ...state,
        isLoading: action.payload,
      };

    default:
      return state;
  }
}

// Auth provider component
export function AuthProvider({ children }) {
  const [state, dispatch] = useReducer(authReducer, initialState);

  // Check authentication status on mount
  useEffect(() => {
    const checkAuthStatus = async () => {
      try {
        dispatch({ type: AUTH_ACTIONS.SET_LOADING, payload: true });
        
        // Check for existing token
        const token = localStorage.getItem('auth_token');
        if (!token) {
          dispatch({ type: AUTH_ACTIONS.SET_LOADING, payload: false });
          return;
        }

        // Verify token and get user data
        const response = await fetch(`${import.meta.env.VITE_API_URL}/api/auth/verify`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          }
        });

        if (response.ok) {
          const data = await response.json();
          dispatch({
            type: AUTH_ACTIONS.LOGIN_SUCCESS,
            payload: {
              user: data.user,
              token: token
            }
          });
        } else {
          // If token is invalid, clean up
          localStorage.removeItem('auth_token');
          dispatch({ type: AUTH_ACTIONS.LOGOUT });
        }
      } catch (error) {
        console.error('Auth check failed:', error);
        localStorage.removeItem('auth_token');
        dispatch({ type: AUTH_ACTIONS.LOGIN_FAILURE, payload: 'Authentication check failed' });
      } finally {
        dispatch({ type: AUTH_ACTIONS.SET_LOADING, payload: false });
      }
    };

    checkAuthStatus();
  }, []); // Empty dependency array - only run on mount

  // Initialize auth state on mount
  useEffect(() => {
    let isSubscribed = true; // For cleanup/prevent state updates after unmount
    
    const initializeAuth = async () => {
      // Prevent multiple initializations
      if (!isSubscribed || state.isAuthenticated) return;
      
      try {
        dispatch({ type: AUTH_ACTIONS.SET_LOADING, payload: true });
        const token = AuthService.getToken();

        if (token) {
          try {
            const user = await AuthService.getCurrentUser();
            if (user && isSubscribed) {
              dispatch({
                type: AUTH_ACTIONS.LOGIN_SUCCESS,
                payload: {
                  user,
                  token,
                },
              });
            }
          } catch (error) {
            console.error('Error fetching user:', error);
            if (isSubscribed) {
              AuthService.removeToken(); // Clean up invalid token
              dispatch({ type: AUTH_ACTIONS.LOGOUT });
            }
          }
        } else {
          if (isSubscribed) {
            dispatch({ type: AUTH_ACTIONS.LOGOUT });
          }
        }
      } finally {
        if (isSubscribed) {
          dispatch({ type: AUTH_ACTIONS.SET_LOADING, payload: false });
        }
      }
    };

    initializeAuth();
    
    // Cleanup function
    return () => {
      isSubscribed = false;
    };
  }, []);

  // Listen for auth events
  useEffect(() => {
    const handleAuthLogin = (event) => {
      dispatch({
        type: AUTH_ACTIONS.LOGIN_SUCCESS,
        payload: {
          user: event.detail,
          token: AuthService.getToken(),
        },
      });
    };

    const handleAuthLogout = () => {
      dispatch({ type: AUTH_ACTIONS.LOGOUT });
    };

    window.addEventListener('auth:login', handleAuthLogin);
    window.addEventListener('auth:logout', handleAuthLogout);

    return () => {
      window.removeEventListener('auth:login', handleAuthLogin);
      window.removeEventListener('auth:logout', handleAuthLogout);
    };
  }, []);

  // Auth actions
  const login = async (email, password) => {
    // Prevent multiple concurrent login attempts
    if (state.isLoading) {
      throw new Error('Login already in progress');
    }
    
    try {
      console.log('AuthContext: Starting login for', email);
      console.log('AuthContext: VITE_API_URL =', import.meta.env.VITE_API_URL);
      const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000';
      const loginUrl = `${apiUrl}/api/auth/login`;
      console.log('AuthContext: Full URL =', loginUrl);
      dispatch({ type: AUTH_ACTIONS.LOGIN_START });
      
      const response = await fetch(loginUrl, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          email: email,
          password: password
        })
      });
      
      console.log('AuthContext: Response status:', response.status);
      console.log('AuthContext: Response ok:', response.ok);
      
      if (!response.ok) {
        let errorMessage = 'Login failed';
        try {
          const errorData = await response.json();
          errorMessage = errorData.detail || errorData.message || 'Login failed';
        } catch (parseError) {
          // If response isn't JSON, use the status text or generic message
          errorMessage = `Server error: ${response.status} ${response.statusText}`;
          console.error('Failed to parse error response as JSON:', parseError);
        }
        throw new Error(errorMessage);
      }
      
      const data = await response.json();
      console.log('AuthContext: Login response received', data);
      
      dispatch({
        type: AUTH_ACTIONS.LOGIN_SUCCESS,
        payload: {
          user: data.user,
          token: data.access_token,
        },
      });
      
      // Store tokens consistently
      localStorage.setItem('auth_token', data.access_token); // Use consistent key
      localStorage.setItem('token', data.access_token); // Keep for compatibility
      if (data.refresh_token) {
        localStorage.setItem('refresh_token', data.refresh_token);
      }
      localStorage.setItem('user', JSON.stringify(data.user));
      
      console.log('AuthContext: Login success dispatched');
      return response;
    } catch (error) {
      console.error('AuthContext: Login error', error);
      dispatch({
        type: AUTH_ACTIONS.LOGIN_FAILURE,
        payload: error.message,
      });
      throw error;
    }
  };

  const register = async (userData) => {
    try {
      dispatch({ type: AUTH_ACTIONS.LOGIN_START });
      
      const response = await AuthService.register(userData);
      
      dispatch({
        type: AUTH_ACTIONS.LOGIN_SUCCESS,
        payload: {
          user: response.user,
          token: response.access_token,
        },
      });
      
      return response;
    } catch (error) {
      dispatch({
        type: AUTH_ACTIONS.LOGIN_FAILURE,
        payload: error.message,
      });
      throw error;
    }
  };

  const logout = async (logoutAllDevices = false) => {
    try {
      await AuthService.logout(logoutAllDevices);
      dispatch({ type: AUTH_ACTIONS.LOGOUT });
    } catch (error) {
      console.error('Logout error:', error);
      // Force logout even if API call fails
      dispatch({ type: AUTH_ACTIONS.LOGOUT });
    }
  };

  const refreshUser = async () => {
    try {
      const user = await AuthService.getCurrentUser();
      dispatch({
        type: AUTH_ACTIONS.SET_USER,
        payload: user,
      });
      return user;
    } catch (error) {
      console.error('Refresh user error:', error);
      throw error;
    }
  };

  const clearError = () => {
    if (state.error) {
      dispatch({
        type: AUTH_ACTIONS.LOGIN_FAILURE,
        payload: null,
      });
    }
  };

  // Context value
  const value = {
    // State
    user: state.user,
    isAuthenticated: state.isAuthenticated,
    isLoading: state.isLoading,
    error: state.error,
    token: state.token,
    
    // Actions
    login,
    register,
    logout,
    refreshUser,
    clearError,
    
    // Utilities
    isAdmin: () => state.user?.role === 'admin',
    hasPermission: (permission) => state.user?.permissions?.includes(permission),
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
}

// Custom hook to use auth context
export function useAuth() {
  const context = useContext(AuthContext);
  
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  
  return context;
}

// HOC for protected routes
export function withAuth(Component) {
  return function AuthenticatedComponent(props) {
    const { isAuthenticated, isLoading } = useAuth();
    
    if (isLoading) {
      return (
        <div className="flex items-center justify-center min-h-screen">
          <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-gray-900"></div>
        </div>
      );
    }
    
    if (!isAuthenticated) {
      return (
        <div className="flex items-center justify-center min-h-screen">
          <div className="text-center">
            <h1 className="text-2xl font-bold text-gray-900 mb-4">
              Authentication Required
            </h1>
            <p className="text-gray-600">
              Please log in to access this page.
            </p>
          </div>
        </div>
      );
    }
    
    return <Component {...props} />;
  };
}

// Protected route component
export function ProtectedRoute({ children, requiredRole = null, requiredPermission = null }) {
  const { isAuthenticated, isLoading, user } = useAuth();
  
  if (isLoading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-gray-900"></div>
      </div>
    );
  }
  
  if (!isAuthenticated) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-center">
          <h1 className="text-2xl font-bold text-gray-900 mb-4">
            Authentication Required
          </h1>
          <p className="text-gray-600">
            Please log in to access this page.
          </p>
        </div>
      </div>
    );
  }
  
  // Check role-based access
  if (requiredRole && user?.role !== requiredRole) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-center">
          <h1 className="text-2xl font-bold text-red-600 mb-4">
            Access Denied
          </h1>
          <p className="text-gray-600">
            You don't have permission to access this page.
          </p>
        </div>
      </div>
    );
  }
  
  // Check permission-based access
  if (requiredPermission && !user?.permissions?.includes(requiredPermission)) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-center">
          <h1 className="text-2xl font-bold text-red-600 mb-4">
            Access Denied
          </h1>
          <p className="text-gray-600">
            You don't have the required permissions.
          </p>
        </div>
      </div>
    );
  }
  
  return children;
}
