// src/services/websocket.js

class WebSocketService {
  constructor() {
    this.socket = null;
  }

  connect(projectId, onMessage, onOpen, onClose) {
    const token = localStorage.getItem("token");

    this.socket = new WebSocket(
      `ws://localhost:8000/ws/${projectId}?token=${token}`
    );

    this.socket.onopen = () => {
      console.log("WebSocket connected");
      if (onOpen) onOpen();
    };

    this.socket.onmessage = (event) => {
      const data = JSON.parse(event.data);
      if (onMessage) onMessage(data);
    };

    this.socket.onclose = () => {
      console.log("WebSocket disconnected");
      if (onClose) onClose();
    };

    this.socket.onerror = (error) => {
      console.error("WebSocket error:", error);
    };
  }

  send(data) {
    if (this.socket && this.socket.readyState === WebSocket.OPEN) {
      this.socket.send(JSON.stringify(data));
    }
  }

  disconnect() {
    if (this.socket) {
      this.socket.close();
    }
  }
}

export default new WebSocketService();