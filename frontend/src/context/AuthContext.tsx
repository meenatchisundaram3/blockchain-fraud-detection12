import React, { createContext, useState, useEffect, useContext } from 'react';
import { api } from '../services/api';

export interface User {
  id: string;
  email: string;
  full_name: string | null;
  role: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

interface AuthContextType {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (token: string) => Promise<void>;
  logout: () => void;
  refreshUser: () => Promise<void>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(true);

  const fetchProfile = async () => {
    try {
      const response = await api.get<User>('/auth/profile');
      if (!response.data?.id) {
        logout();
        return false;
      }
      setUser(response.data);
      localStorage.setItem('user', JSON.stringify(response.data));
      return true;
    } catch {
      logout();
      return false;
    }
  };

  const login = async (token: string) => {
    setIsLoading(true);
    localStorage.setItem('token', token);
    try {
      if (!(await fetchProfile())) {
        throw new Error('The account profile could not be loaded.');
      }
    } finally {
      setIsLoading(false);
    }
  };

  const logout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    setUser(null);
    setIsLoading(false);
  };

  const refreshUser = async () => {
    if (localStorage.getItem('token')) {
      await fetchProfile();
    }
  };

  useEffect(() => {
    const initializeAuth = async () => {
      const token = localStorage.getItem('token');
      const cachedUser = localStorage.getItem('user');

      if (token) {
        if (cachedUser) {
          try {
            setUser(JSON.parse(cachedUser));
            setIsLoading(false);
          } catch {
            localStorage.removeItem('user');
          }
        }
        // Refetch in background to ensure freshness
        await fetchProfile();
      }
      setIsLoading(false);
    };

    initializeAuth();
  }, []);

  return (
    <AuthContext.Provider
      value={{
        user,
        isAuthenticated: !!user,
        isLoading,
        login,
        logout,
        refreshUser,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};
