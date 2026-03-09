import { useState } from "react";
import axios from "axios";

const API = "http://localhost:8000/api";

export const useChat = (projectId) => {
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const fetchChatHistory = async () => {
    try {
      const res = await axios.get(`${API}/chat/${projectId}`);
      setMessages(res.data.messages);
    } catch (err) {
      console.error("Failed to fetch chat history:", err);
    }
  };

  const sendMessage = async (text) => {
    const userMessage = { role: "user", content: text };
    setMessages((prev) => [...prev, userMessage]);
    setLoading(true);

    try {
      const res = await axios.post(`${API}/chat/${projectId}`, {
        message: text,
      });

      const aiMessage = { role: "assistant", content: res.data.reply };
      setMessages((prev) => [...prev, aiMessage]);
    } catch (err) {
      console.error("Chat failed:", err);
    } finally {
      setLoading(false);
    }
  };

  return {
    messages,
    loading,
    fetchChatHistory,
    sendMessage,
  };
};