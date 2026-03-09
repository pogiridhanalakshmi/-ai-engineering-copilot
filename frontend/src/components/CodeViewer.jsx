import React from "react";

const CodeViewer = ({ code }) => {
  return (
    <pre className="bg-gray-900 text-green-400 p-4 rounded overflow-auto text-sm">
      {code}
    </pre>
  );
};

export default CodeViewer;