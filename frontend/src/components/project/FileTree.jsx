import React from "react";

const FileTree = ({ files = [], onSelect }) => {
  return (
    <div className="bg-gray-50 p-3 rounded border">
      <h2 className="font-semibold mb-2">Files</h2>
      <ul className="space-y-1 text-sm">
        {files.map((file, index) => (
          <li
            key={index}
            onClick={() => onSelect(file)}
            className="cursor-pointer hover:text-blue-600"
          >
            {file}
          </li>
        ))}
      </ul>
    </div>
  );
};

export default FileTree;