import React, { useState } from "react";
import FileTree from "../components/project/FileTree";
import CodeViewer from "../components/CodeViewer";
import ChatPanel from "../components/chat/ChatPanel";

const ProjectView = () => {
  const [files] = useState([
    "backend/main.py",
    "backend/routes/auth.py",
    "frontend/App.jsx",
  ]);

  const [selectedFile, setSelectedFile] = useState(null);

  const [messages, setMessages] = useState([]);

  const handleSelectFile = (file) => {
    setSelectedFile(`// Code preview of ${file}\n\nprint("Hello World")`);
  };

  const handleSend = (text) => {
    const newMessages = [
      ...messages,
      { role: "user", content: text },
      { role: "assistant", content: "AI response placeholder..." },
    ];
    setMessages(newMessages);
  };

  return (
    <div className="flex h-screen">
      <div className="w-1/5 p-4 bg-gray-100">
        <FileTree files={files} onSelect={handleSelectFile} />
      </div>

      <div className="w-2/5 p-4">
        {selectedFile ? (
          <CodeViewer code={selectedFile} />
        ) : (
          <p>Select a file to view code</p>
        )}
      </div>

      <div className="w-2/5 p-4">
        <ChatPanel messages={messages} onSend={handleSend} />
      </div>
    </div>
  );
};

export default ProjectView;