document.addEventListener("DOMContentLoaded", () => {
  const chatBtn = document.getElementById("chatBtn");
  const chatModal = document.getElementById("chatModal");
  const sendBtn = document.getElementById("sendBtn");
  const userInput = document.getElementById("userInput");
  const chatMessages = document.getElementById("chatMessages");
  const langSelect = document.getElementById("languageSelect");

  let currentLang = localStorage.getItem("selectedLang") || "es";
  localStorage.setItem("selectedLang", currentLang);

  // ================================
  // 💬 FUNCIÓN: ASEGURAR BOTÓN DE CIERRE "X"
  // ================================
  function ensureCloseButton() {
    let closeChat = document.getElementById("closeChat");
    if (!closeChat) {
      closeChat = document.createElement("button");
      closeChat.id = "closeChat";
      closeChat.className = "close-btn";
      closeChat.textContent = "✖";
      closeChat.addEventListener("click", () => {
        chatModal.classList.remove("open");
      });
      chatModal.appendChild(closeChat);
    }
  }

  // ================================
  // 💬 ABRIR Y CERRAR CHAT
  // ================================
  chatBtn?.addEventListener("click", () => {
    chatModal.classList.add("open");
    ensureCloseButton();

    if (chatMessages.childElementCount === 0) {
      sendMessage(""); // saludo inicial
    }
  });

  // ================================
  // 🌍 CAMBIO DE IDIOMA DINÁMICO
  // ================================
  langSelect?.addEventListener("change", async () => {
    const newLang = langSelect.value;
    const oldLang = currentLang;
    currentLang = newLang;
    localStorage.setItem("selectedLang", newLang);

    // Traducir toda la conversación
    await traducirConversacionCompleta(oldLang, newLang);

    // Traducir saludo si el chat está vacío
    if (chatMessages.childElementCount === 0) {
      await sendMessage("");
    }

    ensureCloseButton(); // asegurar que el botón siga visible
  });

  // ================================
  // ✉️ ENVÍO DE MENSAJES
  // ================================
  sendBtn?.addEventListener("click", sendMessage);
  userInput?.addEventListener("keypress", (e) => {
    if (e.key === "Enter") sendMessage();
  });

  async function sendMessage(msg) {
    const message = msg || userInput.value.trim();
    const lang = currentLang;

    if (!message && msg !== "") return;

    // 💬 Saludo inicial traducido
    if (msg === "") {
      const saludo = await obtenerSaludo(lang);
      appendMessage("bot", saludo);
      ensureCloseButton();
      return;
    }

    appendMessage("user", message);
    userInput.value = "";

    const loading = appendMessage("bot", "⏳ Kairos está pensando...");

    try {
      const res = await fetch("/api/chat/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message, lang }),
      });

      const data = await res.json();
      chatMessages.removeChild(loading);

      let respuesta = data.response || "⚠️ Kairos no respondió correctamente.";

      // 🔁 Asegurar traducción a idioma actual
      respuesta = await traducirTexto(respuesta, "auto", lang);

      appendMessage("bot", respuesta);
    } catch (err) {
      console.error(err);
      chatMessages.removeChild(loading);
      appendMessage("bot", "⚠️ Error de conexión con el servidor.");
    }

    ensureCloseButton();
  }

  // ================================
  // 🗨️ CREAR BURBUJAS DE MENSAJES
  // ================================
  function appendMessage(sender, text) {
    const div = document.createElement("div");
    div.className = sender === "user" ? "user-msg" : "bot-msg";
    div.textContent = text;
    chatMessages.appendChild(div);
    chatMessages.scrollTop = chatMessages.scrollHeight;
    return div;
  }

  // ================================
  // 💬 OBTENER SALUDO TRADUCIDO
  // ================================
  async function obtenerSaludo(lang) {
    const baseSaludo = "¡Hola! Soy Kairos IA. ¿En qué puedo ayudarte hoy?";
    try {
      const res = await fetch("/api/translate/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          texts: [baseSaludo],
          target_lang: lang,
        }),
      });

      const data = await res.json();
      return data.translations ? data.translations[0] : baseSaludo;
    } catch (err) {
      console.error("Error traduciendo saludo:", err);
      return baseSaludo;
    }
  }

  // ================================
  // 🌐 TRADUCIR CONVERSACIÓN COMPLETA
  // ================================
  async function traducirConversacionCompleta(fromLang, toLang) {
    const mensajes = chatMessages.querySelectorAll(".user-msg, .bot-msg");
    if (mensajes.length === 0) return;

    const textos = Array.from(mensajes).map((msg) => msg.textContent.trim());
    if (textos.length === 0) return;

    try {
      const res = await fetch("/api/translate/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          texts: textos,
          source_lang: fromLang,
          target_lang: toLang,
        }),
      });

      const data = await res.json();
      if (data.translations && data.translations.length === textos.length) {
        mensajes.forEach((msg, i) => {
          msg.textContent = data.translations[i];
        });
      }
    } catch (err) {
      console.error("Error traduciendo conversación:", err);
    }
  }

  // ================================
  // 🧠 TRADUCIR TEXTO INDIVIDUAL
  // ================================
  async function traducirTexto(text, from, to) {
    if (!text || from === to) return text;
    try {
      const res = await fetch("/api/translate/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          texts: [text],
          source_lang: from,
          target_lang: to,
        }),
      });

      const data = await res.json();
      return data.translations ? data.translations[0] : text;
    } catch (err) {
      console.error("Error traduciendo texto:", err);
      return text;
    }
  }
});
