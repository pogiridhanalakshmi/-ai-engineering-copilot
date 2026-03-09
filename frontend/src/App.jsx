// src/App.jsx

import React from "react";
import { Routes, Route, Navigate } from "react-router-dom";

import Navbar from "./components/layout/Navbar";
import Sidebar from "./components/layout/Sidebar";

import Dashboard from "./pages/Dashboard";
import ProjectView from "./pages/ProjectView";
import ReviewPage from "./pages/ReviewPage";
import Settings from "./pages/Settings";

import { useAuthContext } from "./context/AuthContext";

// 🔐 Protected Route Component
const ProtectedRoute = ({ children }) => {
  const { user, loading } = useAuthContext();

  if (loading) return <div className="p-6">Loading...</div>;

  if (!user) {
    return <Navigate to="/" />;
  }

  return children;
};

const App = () => {
  const { user } = useAuthContext();

  return (
    <div className="flex flex-col h-screen bg-gray-100">
      {/* Top Navbar */}
      <Navbar />

      <div className="flex flex-1 overflow-hidden">
        {/* Sidebar (only if logged in) */}
        {user && <Sidebar />}

        {/* Main Content */}
        <div className="flex-1 overflow-y-auto p-4">
          <Routes>
            <Route
              path="/"
              element={
                user ? <Navigate to="/dashboard" /> : <Dashboard />
              }
            />

            <Route
              path="/dashboard"
              element={
                <ProtectedRoute>
                  <Dashboard />
                </ProtectedRoute>
              }
            />

            <Route
              path="/project/:id"
              element={
                <ProtectedRoute>
                  <ProjectView />
                </ProtectedRoute>
              }
            />

            <Route
              path="/review"
              element={
                <ProtectedRoute>
                  <ReviewPage />
                </ProtectedRoute>
              }
            />

            <Route
              path="/settings"
              element={
                <ProtectedRoute>
                  <Settings />
                </ProtectedRoute>
              }
            />
          </Routes>
        </div>
      </div>
    </div>
  );
};

export default App;