import React from "react";

const ArchitectureGraph = ({ architecture }) => {
  return (
    <div className="p-4 bg-white border rounded shadow-sm">
      <h2 className="font-semibold mb-2">Architecture</h2>
      <pre className="text-sm bg-gray-100 p-2 rounded">
        {JSON.stringify(architecture, null, 2)}
      </pre>
    </div>
  );
};

export default ArchitectureGraph;