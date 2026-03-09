import React from "react";

const Navbar = () => {
  return (
    <nav className="h-14 bg-gray-900 text-white flex items-center justify-between px-6 shadow-md">
      <h1 className="text-lg font-semibold tracking-wide">
        AI Engineering Copilot
      </h1>

      <div className="flex items-center gap-4">
        <button className="bg-blue-600 px-4 py-1 rounded hover:bg-blue-700 transition">
          New Project
        </button>
        <div className="w-8 h-8 bg-gray-700 rounded-full flex items-center justify-center">
          U
        </div>
      </div>
    </nav>
  );
};

export default Navbar;