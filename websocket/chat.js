class ChatWebSocket {
  constructor(userId, onMessageCallback) {
    this.userId = userId;
    this.onMessageCallback = onMessageCallback;
    this.socket = null;
    this.reconnectAttempts = 0;
    this.maxReconnectAttempts = 5;

    this.connect();
  }

  // =====================================================
  // CONNECT TO WEBSOCKET
  // =====================================================
  connect() {
    this.socket = new WebSocket(
      `ws://localhost:8000/ws/chat/${this.userId}`
    );

    this.socket.onopen = () => {
      console.log("🚀 WebSocket Connected");
      this.reconnectAttempts = 0;
    };

    // =====================================================
    // ⚡ RECEIVE STREAM (FULL SAAS SUPPORT)
    // =====================================================
    this.socket.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);

        // =========================
        // START SIGNAL
        // =========================
        if (data.type === "start") {
          console.log("🧠 AI started thinking...");
        }

        // =========================
        // STREAM CHUNKS (REAL TIME RESPONSE)
        // =========================
        if (data.type === "stream") {
          console.log("⚡ AI chunk:", data.content);
        }

        // =========================
        // END SIGNAL
        // =========================
        if (data.type === "done") {
          console.log("✅ AI response complete");
        }

        // =========================
        // ERROR SIGNAL
        // =========================
        if (data.type === "error") {
          console.error("❌ AI Error:", data.message);
        }

        // =========================
        // CALLBACK TO UI (REACT / FRONTEND)
        // =========================
        if (this.onMessageCallback) {
          this.onMessageCallback(data);
        }

      } catch (err) {
        console.error("Invalid WS message:", err);
      }
    };

    this.socket.onclose = () => {
      console.log("⚠️ WebSocket Disconnected");
      this.reconnect();
    };

    this.socket.onerror = (err) => {
      console.error("❌ WebSocket Error:", err);
    };
  }

  // =====================================================
  // AUTO RECONNECT SYSTEM
  // =====================================================
  reconnect() {
    if (this.reconnectAttempts >= this.maxReconnectAttempts) {
      console.log("❌ Max reconnect attempts reached");
      return;
    }

    this.reconnectAttempts++;

    console.log(`♻️ Reconnecting... (${this.reconnectAttempts})`);

    setTimeout(() => {
      this.connect();
    }, 2000);
  }

  // =====================================================
  // SEND MESSAGE TO BACKEND
  // =====================================================
  sendMessage(message, provider = "groq", system_prompt = null) {
    if (!this.socket || this.socket.readyState !== 1) {
      console.error("WebSocket not connected");
      return;
    }

    this.socket.send(
      JSON.stringify({
        message,
        provider,
        system_prompt,
      })
    );
  }

  // =====================================================
  // CLOSE CONNECTION
  // =====================================================
  close() {
    if (this.socket) {
      this.socket.close();
    }
  }
}

export default ChatWebSocket;