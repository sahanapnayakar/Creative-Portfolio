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

app.config['SECRET_KEY'] = 'portfolio-creative-secret-key-2026'
app.config['DATABASE'] = 'database.db'

CORS(app)

# Register Blueprints (MVC Controllers)
app.register_blueprint(contact_bp)
app.register_blueprint(page_bp)

# Initialize Database Schema & Seed Data
init_db(app)

if __name__ == '__main__':
    print("Starting Portfolio Web Application on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
