document.addEventListener("DOMContentLoaded", async () => {
  const langSelect = document.getElementById("languageSelect");
  const defaultLang = localStorage.getItem("selectedLang") || (navigator.language ? navigator.language.slice(0,2) : "es");
  let currentLang = defaultLang;

  // Idiomas disponibles
  const languages = [
    { code: "en", name: "🇺🇸 English" },
    { code: "es", name: "🇪🇸 Español" },
    { code: "fr", name: "🇫🇷 Français" },
    { code: "de", name: "🇩🇪 Deutsch" },
    { code: "pt", name: "🇧🇷 Português" },
    { code: "ru", name: "🇷🇺 Русский" },
    { code: "ar", name: "🇸🇦 العربية" },
    { code: "zh", name: "🇨🇳 中文" },
    { code: "hi", name: "🇮🇳 हिन्दी" },
    { code: "ja", name: "🇯🇵 日本語" },
  ];

  // Cargar selector de idioma
  if(langSelect){
    langSelect.innerHTML = "";
    languages.forEach(lang => {
      const opt = document.createElement("option");
      opt.value = lang.code;
      opt.textContent = lang.name;
      if(lang.code === currentLang) opt.selected = true;
      langSelect.appendChild(opt);
    });
  }

  // ==============================
  // Función para traducir la interfaz
  // ==============================
  async function applyLanguage(lang){
    const elements = document.querySelectorAll("h1,h2,h3,h4,h5,h6,p,a,li,button,label,span,strong,small,div,input[placeholder]");
    const texts = [], map = [];
    elements.forEach(el => {
      let text = el.placeholder ? el.placeholder.trim() : el.textContent.trim();
      if(text && text.length > 1){
        texts.push(text);
        map.push(el);
      }
    });
    if(texts.length === 0) return;

    try{
      const res = await fetch("/api/chat/translate", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({ texts, lang })
      });
      const data = await res.json();
      if(data.translations && data.translations.length === texts.length){
        data.translations.forEach((t,i)=>{
          const el = map[i];
          if(el.placeholder) el.placeholder = t;
          else el.textContent = t;
        });
      }
    } catch(err){ console.error("❌ Error traduciendo interfaz:", err);}
  }

  // ==============================
  // Función para enviar mensaje al chat
  // ==============================
  async function sendChatMessage(message){
    try{
      const res = await fetch("/api/chat", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({ message, lang: currentLang })
      });
      const data = await res.json();
      return data.response;
    } catch(err){ console.error("❌ Error en chat:", err); return "⚠️ Error de conexión"; }
  }

  // ==============================
  // Saludo automático
  // ==============================
  const chatBox = document.getElementById("chatBox");
  if(chatBox){
    const greeting = await sendChatMessage("");
    chatBox.innerHTML = `<div class='bot-message'>${greeting}</div>`;
  }

  // ==============================
  // Manejo del formulario de chat
  // ==============================
  const chatForm = document.getElementById("chat-form");
  if(chatForm){
    chatForm.addEventListener("submit", async e => {
      e.preventDefault();
      const input = document.getElementById("chat-input");
      const msg = input.value.trim();
      if(!msg) return;
      // Mostrar mensaje del usuario
      chatBox.innerHTML += `<div class='user-message'>${msg}</div>`;
      input.value = "";
      chatBox.scrollTop = chatBox.scrollHeight;
      // Respuesta del bot
      const botResponse = await sendChatMessage(msg);
      chatBox.innerHTML += `<div class='bot-message'>${botResponse}</div>`;
      chatBox.scrollTop = chatBox.scrollHeight;
    });
  }

  // ==============================
  // Cambio de idioma manual
  // ==============================
  if(langSelect){
    langSelect.addEventListener("change", async e=>{
      currentLang = e.target.value;
      localStorage.setItem("selectedLang", currentLang);
      await applyLanguage(currentLang);
      // Actualizar saludo del chat
      if(chatBox){
        const greeting = await sendChatMessage("");
        chatBox.innerHTML = `<div class='bot-message'>${greeting}</div>`;
      }
    });
  }

  // ==============================
  // Funciones adicionales de tu main.js
  // ==============================
  window.analyzeChat = async () => {
    const text = document.getElementById("chat-input").value;
    const res = await fetch("/api/chat/analyze", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({ text })
    });
    document.getElementById("chat-result").innerText = JSON.stringify(await res.json(), null,2);
  }

  window.translateText = async () => {
    const text = document.getElementById("translate-text").value;
    const source = document.getElementById("translate-source").value;
    const target = document.getElementById("translate-target").value;
    const res = await fetch("/api/translate/translate", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({ text, source, target })
    });
    document.getElementById("translate-result").innerText = JSON.stringify(await res.json(), null,2);
  }

  window.analyzeNeuro = async () => {
    const file = document.getElementById("neuro-image").files[0];
    if(!file) return alert("Selecciona una imagen primero");
    const reader = new FileReader();
    reader.onload = async ()=>{
      const base64 = reader.result.split(",")[1];
      const res = await fetch("/api/neuro/analyze_frame", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({ image_b64: base64 })
      });
      document.getElementById("neuro-result").innerText = JSON.stringify(await res.json(), null,2);
    };
    reader.readAsDataURL(file);
  }

  window.buildPath = async () => {
    const profile = JSON.parse(document.getElementById("learning-profile").value);
    const res = await fetch("/api/learning/build_path", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({ profile })
    });
    document.getElementById("learning-result").innerText = JSON.stringify(await res.json(), null,2);
  }

  window.getEthicsQuiz = async () => {
    const res = await fetch("/api/ethics/quiz");
    document.getElementById("ethics-result").innerText = JSON.stringify(await res.json(), null,2);
  }

  // ==============================
  // Auto inicio: traducir interfaz
  // ==============================
  await applyLanguage(currentLang);
});
