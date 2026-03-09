import React from "react";

const Sidebar = () => {
  return (
    <aside className="w-64 bg-gray-800 text-gray-200 h-screen p-4">
      <ul className="space-y-3">
        <li className="hover:text-white cursor-pointer">Dashboard</li>
        <li className="hover:text-white cursor-pointer">Projects</li>
        <li className="hover:text-white cursor-pointer">Reviews</li>
        <li className="hover:text-white cursor-pointer">Settings</li>
      </ul>
    </aside>
  );
};

export default Sidebar;