from flask import Blueprint, request, jsonify
from backend.models.contact_model import ContactModel
from backend.models.database import close_db

contact_bp = Blueprint('contact_api', __name__, url_prefix='/api')

@contact_bp.teardown_app_request
def teardown_db_session(exception=None):
    close_db(exception)

@contact_bp.route('/contact', methods=['POST'])
def submit_contact():
    """REST API endpoint to process contact form submissions and store in database."""
    data = request.get_json() or {}
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    subject = data.get('subject', '').strip()
    message = data.get('message', '').strip()

    if not name or not email or not message:
        return jsonify({
            'success': False,
            'error': 'Name, email, and message are required fields.'
        }), 400

    try:
        contact_id = ContactModel.create(name, email, subject, message)
        return jsonify({
            'success': True,
            'message': 'Thank you! Your message has been received.',
            'id': contact_id
        }), 201
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Failed to process request: {str(e)}'
        }), 500

@contact_bp.route('/contacts', methods=['GET'])
def list_contacts():
    """REST API endpoint to fetch stored contact messages."""
    try:
        messages = ContactModel.get_all()
        return jsonify({
            'success': True,
            'count': len(messages),
            'data': messages
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
