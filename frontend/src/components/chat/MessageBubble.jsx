import React from "react";

const MessageBubble = ({ message }) => {
  const isUser = message.role === "user";

  return (
    <div
      className={`p-3 rounded max-w-md ${
        isUser ? "bg-blue-600 text-white self-end" : "bg-gray-200 text-black"
      }`}
    >
      {message.content}
    </div>
  );
};

export default MessageBubble;