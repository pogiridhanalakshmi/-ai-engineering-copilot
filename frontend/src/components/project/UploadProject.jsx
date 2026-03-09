import React, { useState } from "react";

const UploadProject = ({ onUpload }) => {
  const [file, setFile] = useState(null);

  const handleUpload = () => {
    if (file && onUpload) onUpload(file);
  };

  return (
    <div className="p-4 border border-gray-300 rounded bg-white shadow-sm">
      <input
        type="file"
        onChange={(e) => setFile(e.target.files[0])}
        className="mb-3"
      />
      <button
        onClick={handleUpload}
        className="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700"
      >
        Upload
      </button>
    </div>
  );
};

export default UploadProject;