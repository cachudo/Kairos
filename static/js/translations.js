// ===============================
// translations.js - Traducción dinámica del index.html
// ===============================
const translations = {
  es: {
    subtitle: "Mediador | Traducción | Ética | Neuroeducación | Aprendizaje",
    sectionTitle: "Bienvenido a Kairos IA",
    card1Title: "💬 Mediador IA",
    card1Desc: "Analiza mensajes y promueve la empatía en el aula.",
    card2Title: "🌐 Traducción Intercultural",
    card2Desc: "Traduce entre español, inglés y quechua fácilmente.",
    card3Title: "🧭 Ética Digital",
    card3Desc: "Explora decisiones éticas y privacidad educativa.",
    card4Title: "🧠 Neuroeducación",
    card4Desc: "Analiza emociones y atención en entornos educativos.",
    card5Title: "📘 Ruta de Aprendizaje",
    card5Desc: "Construye un camino personalizado según tu perfil.",
    chatBtn: "💬 ¿Necesitas ayuda?",
    footerText: "© 2025 Kairos Edu — Creado por Alex Santillán"
  },
  en: {
    subtitle: "Mediator | Translation | Ethics | Neuroeducation | Learning",
    sectionTitle: "Welcome to Kairos AI",
    card1Title: "💬 AI Mediator",
    card1Desc: "Analyzes messages and promotes empathy in the classroom.",
    card2Title: "🌐 Intercultural Translation",
    card2Desc: "Translate easily between Spanish, English, and Quechua.",
    card3Title: "🧭 Digital Ethics",
    card3Desc: "Explore ethical decisions and digital privacy.",
    card4Title: "🧠 Neuroeducation",
    card4Desc: "Analyze emotions and attention in educational contexts.",
    card5Title: "📘 Learning Path",
    card5Desc: "Build a personalized learning route based on your profile.",
    chatBtn: "💬 Need help?",
    footerText: "© 2025 Kairos Edu — Created by Alex Santillán"
  },
  qu: {
    subtitle: "Rimaykunata yachachiy | Traducción | Sumaq llapa | Yachay hampiy | Yachay ñan",
    sectionTitle: "Kusikuy Kairos IA-man",
    card1Title: "💬 Yachachiq IA",
    card1Desc: "Rimaykunata qhawachiyta yachachiyta yanapan.",
    card2Title: "🌐 Rimaykuna Taqe",
    card2Desc: "Español, Inglés, Quechua rimaykunawan traduciymi.",
    card3Title: "🧭 Llapa sumaqqa",
    card3Desc: "Yachaypi runakunapa llapa sumaqta qhaway.",
    card4Title: "🧠 Yachay hampiy",
    card4Desc: "Sonqoykita yuyaykita yachachiyta qhaway.",
    card5Title: "📘 Yachay Ñan",
    card5Desc: "Ñawpaq yachayta ruwachiy qampaq rikch'ayta.",
    chatBtn: "💬 Yanapayta munanki?",
    footerText: "© 2025 Kairos Edu — Ruwasqa Alex Santillán"
  }
};

// Selector de idioma
document.getElementById("langSelect").addEventListener("change", (e) => {
  const lang = e.target.value;
  const t = translations[lang];

  for (const key in t) {
    const el = document.getElementById(key);
    if (el) el.innerHTML = t[key];
  }
  document.getElementById("chatBtn").innerHTML = t.chatBtn;
});
