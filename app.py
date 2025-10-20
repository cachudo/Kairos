# ==========================================
# 🌐 Kairos Edu — Servidor Flask principal
# ==========================================
import os
from dotenv import load_dotenv
from flask import Flask, render_template, jsonify
from flask_cors import CORS

# ============================
# 🔹 CARGA DE VARIABLES .env
# ============================
load_dotenv()
api_key = os.getenv("AIML_API_KEY")

if not api_key:
    print("❌ ERROR: No se encontró AIML_API_KEY en el archivo .env")
else:
    print(f"🔑 AIML_API_KEY cargada correctamente ({api_key[:6]}...{api_key[-4:]})")

# ============================
# 🔹 IMPORTAR BLUEPRINTS Y DB
# ============================
from controllers.chat_controller import chat_bp
from controllers.translate_controller import translate_bp
from database.db_connection import db_init

def create_app():
    """Configura y crea la aplicación Flask"""
    app = Flask(__name__, static_folder="static", template_folder="templates")
    app.config["SECRET_KEY"] = os.getenv("FLASK_SECRET_KEY", "supersecretkey123")
    CORS(app)

    # --------------------------
    # 🔹 BASE DE DATOS
    # --------------------------
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///kairos.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db_init(app)

    # --------------------------
    # 🔹 BLUEPRINTS
    # --------------------------
    app.register_blueprint(chat_bp, url_prefix="/api/chat")
    app.register_blueprint(translate_bp, url_prefix="/api/translate")

    # --------------------------
    # 🌍 RUTA PRINCIPAL
    # --------------------------
    @app.route("/")
    def index():
        return render_template("index.html")

    # --------------------------
    # ⚠️ MANEJO GLOBAL DE ERRORES
    # --------------------------
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "404 NOT FOUND", "message": str(e)}), 404

    @app.errorhandler(500)
    def internal_error(e):
        import traceback
        print("\n💥 ERROR INTERNO DEL SERVIDOR 💥")
        traceback.print_exc()
        return jsonify({"error": "500 INTERNAL SERVER ERROR", "message": str(e)}), 500

    return app


# ============================
# 🚀 EJECUCIÓN DEL SERVIDOR
# ============================
if __name__ == "__main__":
    app = create_app()
    api_key = os.getenv("AIML_API_KEY")

    print("\n==============================")
    if api_key:
        print(f"✅ API Key detectada correctamente: {api_key[:6]}...{api_key[-4:]}")
    else:
        print("❌ ERROR: No se encontró AIML_API_KEY.")
        print("➡️  Asegúrate de tener un archivo .env en la raíz con la línea:")
        print("   AIML_API_KEY=tu_clave_real_aquí")
    print("==============================\n")

    print("✅ Servidor Flask iniciado correctamente en http://127.0.0.1:5000")
    app.run(debug=True)
