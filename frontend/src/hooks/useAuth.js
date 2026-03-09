import { useState, useEffect } from "react";
import axios from "axios";

const API = "http://localhost:8000/api";

export const useAuth = () => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem("token");
    if (token) {
      axios.defaults.headers.common["Authorization"] = `Bearer ${token}`;
      setUser({ authenticated: true });
    }
    setLoading(false);
  }, []);

  const login = async (email, password) => {
    try {
      const res = await axios.post(`${API}/auth/login`, {
        email,
        password,
      });

      const token = res.data.access_token;
      localStorage.setItem("token", token);
      axios.defaults.headers.common["Authorization"] = `Bearer ${token}`;
      setUser({ authenticated: true });
    } catch (err) {
      console.error("Login failed:", err);
      throw err;
    }
  };

  const register = async (name, email, password) => {
    try {
      await axios.post(`${API}/auth/register`, {
        name,
        email,
        password,
      });
    } catch (err) {
      console.error("Registration failed:", err);
      throw err;
    }
  };

  const logout = () => {
    localStorage.removeItem("token");
    delete axios.defaults.headers.common["Authorization"];
    setUser(null);
  };

  return {
    user,
    loading,
    login,
    register,
    logout,
  };
};