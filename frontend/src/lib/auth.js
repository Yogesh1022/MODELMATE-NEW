// API endpoints for authentication
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

// Common fetch configuration
const fetchConfig = {
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json',
  }
};

// Get auth header
const getAuthHeader = () => {
  const token = localStorage.getItem('auth_token') || localStorage.getItem('token');
  return token ? { 'Authorization': `Bearer ${token}` } : {};
};

// Fetch with auth
const authenticatedFetch = async (url, options = {}) => {
  const headers = {
    ...fetchConfig.headers,
    ...getAuthHeader(),
    ...options.headers,
  };

  try {
    const response = await fetch(url, {
      ...options,
      headers,
    });

    // Handle 401 Unauthorized
    if (response.status === 401) {
      // Try to refresh token
      const refreshed = await refreshToken();
      if (refreshed) {
        // Retry the original request with new token
        return fetch(url, {
          ...options,
          headers: {
            ...headers,
            ...getAuthHeader(),
          },
        });
      } else {
        // If refresh failed, redirect to login
        localStorage.clear();
        window.location.href = '/login';
        throw new Error('Session expired. Please login again.');
      }
    }

    return response;
  } catch (error) {
    if (!error.message.includes('Session expired')) {
      console.error('Network error:', error);
      throw new Error('Network error. Please check your connection.');
    }
    throw error;
  }
};

// Handle fetch errors
const handleFetchError = async (response) => {
  if (!response.ok) {
    try {
      const errorData = await response.json();
      throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
    } catch (e) {
      if (e instanceof SyntaxError) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      throw e;
    }
  }
  return response;
};

export const AuthService = {
  refreshToken: async () => {
    const refresh_token = localStorage.getItem('refresh_token');
    if (!refresh_token) return false;

    try {
      const response = await fetch(`${API_URL}/api/auth/refresh`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${refresh_token}`
        },
      });

      if (!response.ok) {
        localStorage.removeItem('token');
        localStorage.removeItem('refresh_token');
        localStorage.removeItem('user');
        return false;
      }

      const data = await response.json();
      localStorage.setItem('token', data.access_token);
      if (data.refresh_token) {
        localStorage.setItem('refresh_token', data.refresh_token);
      }
      return true;
    } catch (error) {
      localStorage.removeItem('token');
      localStorage.removeItem('refresh_token');
      localStorage.removeItem('user');
      throw new Error('Session expired. Please login again.');
    }
  },

  login: async (email, password) => {
    try {
      const response = await fetch(`${API_URL}/api/auth/login`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json'
        },
        body: JSON.stringify({
          email: email,
          password: password
        }),
      });

      if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || 'Login failed');
      }

      const data = await response.json();
      // Store tokens and user data
      localStorage.setItem('token', data.access_token);
      localStorage.setItem('refresh_token', data.refresh_token);
      localStorage.setItem('user', JSON.stringify(data.user));
      return data;
    } catch (error) {
      throw new Error(error.message || 'Login failed');
    }
  },

  register: async (username, email, password) => {
    try {
      const response = await authenticatedFetch(`${API_URL}/api/auth/register`, {
        method: 'POST',
        body: JSON.stringify({ 
          username, 
          email, 
          password, 
          confirm_password: password
        }),
      });

      if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || 'Registration failed');
      }

      const data = await response.json();
      // Store the token and user data consistently
      localStorage.setItem('auth_token', data.access_token);
      localStorage.setItem('token', data.access_token); // Keep for compatibility
      localStorage.setItem('user', JSON.stringify(data.user));
      return data;
    } catch (error) {
      throw new Error(error.message || 'Registration failed');
    }
  },

  logout: () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
  },

  getCurrentUser: () => {
    const user = localStorage.getItem('user');
    return user ? JSON.parse(user) : null;
  },

  getToken: () => {
    return localStorage.getItem('auth_token') || localStorage.getItem('token');
  },

  isAuthenticated: () => {
    return !!(localStorage.getItem('auth_token') || localStorage.getItem('token'));
  }
};
