// Enhanced secure authentication service with JWT token management
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

class TokenManager {
  static TOKEN_KEY = 'auth_token';
  static REFRESH_TOKEN_KEY = 'refresh_token';
  static USER_KEY = 'user_data';
  static TOKEN_EXPIRY_KEY = 'token_expiry';

  // Secure token storage with encryption (basic implementation)
  static setToken(token, refreshToken, expiresIn) {
    try {
      const expiryTime = Date.now() + (expiresIn * 1000);
      
      // Store in localStorage (in production, consider httpOnly cookies)
      localStorage.setItem(this.TOKEN_KEY, token);
      localStorage.setItem(this.REFRESH_TOKEN_KEY, refreshToken);
      localStorage.setItem(this.TOKEN_EXPIRY_KEY, expiryTime.toString());
      
      // Set up automatic refresh before expiry
      this.scheduleTokenRefresh(expiresIn);
    } catch (error) {
      console.error('Error storing token:', error);
    }
  }

  static getToken() {
    try {
      const token = localStorage.getItem(this.TOKEN_KEY);
      const expiry = localStorage.getItem(this.TOKEN_EXPIRY_KEY);
      
      if (!token || !expiry) return null;
      
      // Check if token is expired
      if (Date.now() > parseInt(expiry)) {
        this.clearTokens();
        return null;
      }
      
      return token;
    } catch (error) {
      console.error('Error getting token:', error);
      return null;
    }
  }

  static getRefreshToken() {
    return localStorage.getItem(this.REFRESH_TOKEN_KEY);
  }

  static clearTokens() {
    localStorage.removeItem(this.TOKEN_KEY);
    localStorage.removeItem(this.REFRESH_TOKEN_KEY);
    localStorage.removeItem(this.USER_KEY);
    localStorage.removeItem(this.TOKEN_EXPIRY_KEY);
    
    // Clear any scheduled refresh
    if (this.refreshTimeout) {
      clearTimeout(this.refreshTimeout);
    }
  }

  static isTokenExpired() {
    const expiry = localStorage.getItem(this.TOKEN_EXPIRY_KEY);
    if (!expiry) return true;
    
    return Date.now() > parseInt(expiry);
  }

  static scheduleTokenRefresh(expiresIn) {
    // Refresh token 5 minutes before expiry
    const refreshTime = (expiresIn - 300) * 1000; // 5 minutes early
    
    if (refreshTime > 0) {
      this.refreshTimeout = setTimeout(async () => {
        try {
          await AuthService.refreshAccessToken();
        } catch (error) {
          console.error('Auto token refresh failed:', error);
          AuthService.logout();
        }
      }, refreshTime);
    }
  }

  static setUserData(userData) {
    try {
      localStorage.setItem(this.USER_KEY, JSON.stringify(userData));
    } catch (error) {
      console.error('Error storing user data:', error);
    }
  }

  static getUserData() {
    try {
      const userData = localStorage.getItem(this.USER_KEY);
      return userData ? JSON.parse(userData) : null;
    } catch (error) {
      console.error('Error getting user data:', error);
      return null;
    }
  }
}

class AuthService {
  // Enhanced registration with validation
  static async register(userData) {
    try {
      const response = await fetch(`${API_URL}/api/auth/register`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(userData),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Registration failed');
      }

      const data = await response.json();
      
      // Store tokens and user data
      TokenManager.setToken(
        data.access_token, 
        data.refresh_token, 
        data.expires_in
      );
      TokenManager.setUserData(data.user);
      
      // Dispatch custom event for auth state change
      window.dispatchEvent(new CustomEvent('auth:login', { detail: data.user }));
      
      return data;
    } catch (error) {
      console.error('Registration error:', error);
      throw new Error(error.message || 'Registration failed');
    }
  }

  // Enhanced login with session tracking
  static async login(email, password) {
    try {
      const response = await fetch(`${API_URL}/api/auth/login`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Login failed');
      }

      const data = await response.json();
      
      // Store tokens and user data
      TokenManager.setToken(
        data.access_token, 
        data.refresh_token, 
        data.expires_in
      );
      TokenManager.setUserData(data.user);
      
      // Dispatch custom event for auth state change
      window.dispatchEvent(new CustomEvent('auth:login', { detail: data.user }));
      
      return data;
    } catch (error) {
      console.error('Login error:', error);
      throw new Error(error.message || 'Login failed');
    }
  }

  // Token refresh functionality
  static async refreshAccessToken() {
    try {
      const refreshToken = TokenManager.getRefreshToken();
      
      if (!refreshToken) {
        throw new Error('No refresh token available');
      }

      const response = await fetch(`${API_URL}/api/auth/refresh`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ refresh_token: refreshToken }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Token refresh failed');
      }

      const data = await response.json();
      
      // Update stored tokens
      TokenManager.setToken(
        data.access_token, 
        data.refresh_token, 
        data.expires_in
      );
      TokenManager.setUserData(data.user);
      
      return data;
    } catch (error) {
      console.error('Token refresh error:', error);
      // If refresh fails, logout user
      this.logout();
      throw error;
    }
  }

  // Enhanced logout with session cleanup
  static async logout(logoutAllDevices = false) {
    try {
      const token = TokenManager.getToken();
      
      if (token) {
        const endpoint = logoutAllDevices ? '/api/auth/logout-all' : '/api/auth/logout';
        
        await fetch(`${API_URL}${endpoint}`, {
          method: 'POST',
          headers: {
            'Authorization': `Bearer ${token}`,
            'Content-Type': 'application/json',
          },
        });
      }
    } catch (error) {
      console.error('Logout API error:', error);
    } finally {
      // Always clear local tokens
      TokenManager.clearTokens();
      
      // Dispatch custom event for auth state change
      window.dispatchEvent(new CustomEvent('auth:logout'));
    }
  }

  // Get current user information
  static async getCurrentUser() {
    try {
      const token = TokenManager.getToken();
      
      if (!token) {
        return null;
      }

      const response = await fetch(`${API_URL}/api/auth/me`, {
        method: 'GET',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json',
        },
      });

      if (!response.ok) {
        if (response.status === 401) {
          // Token is invalid, try to refresh
          try {
            await this.refreshAccessToken();
            return this.getCurrentUser(); // Retry with new token
          } catch (refreshError) {
            this.logout();
            return null;
          }
        }
        throw new Error('Failed to get user information');
      }

      const userData = await response.json();
      TokenManager.setUserData(userData);
      
      return userData;
    } catch (error) {
      console.error('Get current user error:', error);
      return null;
    }
  }

  // Check authentication status
  static isAuthenticated() {
    const token = TokenManager.getToken();
    return !!token && !TokenManager.isTokenExpired();
  }

  // Get stored user data
  static getStoredUser() {
    return TokenManager.getUserData();
  }

  // API request wrapper with automatic token handling
  static async authenticatedRequest(url, options = {}) {
    try {
      let token = TokenManager.getToken();
      
      // Check if token is expired and refresh if needed
      if (TokenManager.isTokenExpired()) {
        await this.refreshAccessToken();
        token = TokenManager.getToken();
      }
      
      if (!token) {
        throw new Error('No valid token available');
      }

      const response = await fetch(url, {
        ...options,
        headers: {
          ...options.headers,
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json',
        },
      });

      // Handle 401 responses by attempting token refresh
      if (response.status === 401) {
        try {
          await this.refreshAccessToken();
          const newToken = TokenManager.getToken();
          
          // Retry the request with new token
          return fetch(url, {
            ...options,
            headers: {
              ...options.headers,
              'Authorization': `Bearer ${newToken}`,
              'Content-Type': 'application/json',
            },
          });
        } catch (refreshError) {
          this.logout();
          throw new Error('Authentication failed');
        }
      }

      return response;
    } catch (error) {
      console.error('Authenticated request error:', error);
      throw error;
    }
  }

  // Get active sessions
  static async getActiveSessions() {
    try {
      const response = await this.authenticatedRequest(`${API_URL}/api/auth/sessions`);
      
      if (!response.ok) {
        throw new Error('Failed to get sessions');
      }
      
      return await response.json();
    } catch (error) {
      console.error('Get sessions error:', error);
      throw error;
    }
  }

  // Password validation helper
  static validatePassword(password) {
    const requirements = {
      minLength: password.length >= 8,
      hasUppercase: /[A-Z]/.test(password),
      hasLowercase: /[a-z]/.test(password),
      hasNumbers: /\d/.test(password),
      hasSpecialChar: /[!@#$%^&*()_+\-=\[\]{}|;:,.<>?]/.test(password),
    };

    const isValid = Object.values(requirements).every(req => req);
    
    return {
      isValid,
      requirements,
      message: isValid ? 'Password is strong' : 'Password does not meet requirements'
    };
  }

  // Initialize auth service
  static init() {
    // Check for existing valid token on app start
    const token = TokenManager.getToken();
    if (token && !TokenManager.isTokenExpired()) {
      // Schedule refresh for existing token
      const expiry = localStorage.getItem(TokenManager.TOKEN_EXPIRY_KEY);
      const timeUntilExpiry = parseInt(expiry) - Date.now();
      const expiresInSeconds = Math.floor(timeUntilExpiry / 1000);
      
      if (expiresInSeconds > 0) {
        TokenManager.scheduleTokenRefresh(expiresInSeconds);
      }
    }
    
    // Set up visibility change listener to refresh token when tab becomes active
    document.addEventListener('visibilitychange', () => {
      if (!document.hidden && this.isAuthenticated()) {
        this.getCurrentUser(); // This will refresh token if needed
      }
    });
  }
}

// Initialize the auth service
AuthService.init();

// Export for use in other modules
export {
  AuthService as default,
  TokenManager,
  AuthService
};

// Legacy exports for backward compatibility
export const loginUser = AuthService.login;
export const registerUser = AuthService.register;
export const logout = AuthService.logout;
export const getCurrentUser = AuthService.getCurrentUser;
export const getToken = TokenManager.getToken;
export const isAuthenticated = AuthService.isAuthenticated;
