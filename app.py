import os
from flask import Flask
from flask_cors import CORS
from backend.controllers.contact_controller import contact_bp
from backend.controllers.page_controller import page_bp
from backend.models.database import init_db

app = Flask(
    __name__,
    template_folder=os.path.join('frontend', 'templates'),
    static_folder=os.path.join('frontend', 'static')
)

app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'portfolio-creative-secret-key-2026')
app.config['DATABASE'] = os.environ.get('DATABASE_PATH', 'database.db')

CORS(app)

# Register Blueprints (MVC Controllers)
app.register_blueprint(contact_bp)
app.register_blueprint(page_bp)

# Initialize Database Schema & Seed Data
init_db(app)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"Starting Portfolio Web Application on http://0.0.0.0:{port}")
    app.run(host='0.0.0.0', port=port, debug=False)
