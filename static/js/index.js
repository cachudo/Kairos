document.addEventListener("DOMContentLoaded", () => {
  const langSelect = document.getElementById("languageSelect");
  const chatBox = document.getElementById("chatBox");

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

  // Idioma por defecto
  let currentLang =
    localStorage.getItem("selectedLang") ||
    (navigator.language ? navigator.language.slice(0, 2) : "es");

  // Cargar opciones del selector
  if (langSelect) {
    langSelect.innerHTML = "";
    languages.forEach((lang) => {
      const opt = document.createElement("option");
      opt.value = lang.code;
      opt.textContent = lang.name;
      if (lang.code === currentLang) opt.selected = true;
      langSelect.appendChild(opt);
    });
  }

  // Función rápida para traducir textos
  async function translateTexts(texts, lang) {
    try {
      const res = await fetch("/api/translate/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ texts, lang }),
      });
      const data = await res.json();
      return data.translations || [];
    } catch (err) {
      console.error("❌ Error al traducir:", err);
      return texts;
    }
  }

  // Aplicar traducción completa a la interfaz
  async function applyLanguage(lang) {
    const elements = document.querySelectorAll(
      "h1, h2, h3, h4, h5, h6, p, a, li, button, label, span, strong, small, div, input[placeholder]"
    );

    const texts = [];
    const map = [];

    elements.forEach((el) => {
      let text = el.placeholder ? el.placeholder.trim() : el.textContent.trim();
      if (text && text.length > 1) {
        texts.push(text);
        map.push(el);
      }
    });

    if (texts.length === 0) return;

    const translations = await translateTexts(texts, lang);

    translations.forEach((t, i) => {
      const el = map[i];
      if (el.placeholder) el.placeholder = t;
      else el.textContent = t;
    });
  }

  // Saludo inicial del chat
  async function greetInLanguage(lang) {
    try {
      const res = await fetch("/api/chat/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: "", lang }),
      });
      const data = await res.json();
      if (chatBox && data.response) {
        chatBox.innerHTML = `<div class="bot-message">${data.response}</div>`;
      }
    } catch (err) {
      console.error("❌ Error saludo chat:", err);
    }
  }

  // Evento de cambio de idioma manual
  if (langSelect) {
    langSelect.addEventListener("change", async (e) => {
      currentLang = e.target.value;
      localStorage.setItem("selectedLang", currentLang);
      await applyLanguage(currentLang);
      await greetInLanguage(currentLang);
    });
  }

  // Solo se traduce y saluda una vez (cuando se elige)
  greetInLanguage(currentLang);
});
