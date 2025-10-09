import os
from flask import Flask, render_template
from dotenv import load_dotenv
from database.db_connection import db_init
from controllers.chat_controller import chat_bp
from controllers.neuro_controller import neuro_bp
from controllers.translate_controller import translate_bp
from controllers.ethics_controller import ethics_bp
from controllers.learning_controller import learning_bp
from flask_cors import CORS

load_dotenv()  # carga variables .env

def create_app():
    app = Flask(__name__, static_folder='static', template_folder='templates')
    app.config.from_object('config.Config')
    CORS(app)

    # Inicializa BD (SQLAlchemy)
    db_init(app)

    # Register blueprints
    app.register_blueprint(chat_bp, url_prefix='/api/chat')
    app.register_blueprint(neuro_bp, url_prefix='/api/neuro')
    app.register_blueprint(translate_bp, url_prefix='/api/translate')
    app.register_blueprint(ethics_bp, url_prefix='/api/ethics')
    app.register_blueprint(learning_bp, url_prefix='/api/learning')

    @app.route('/')
    def index():
        return render_template('index.html')

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
