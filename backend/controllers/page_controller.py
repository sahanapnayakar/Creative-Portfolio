from flask import Blueprint, render_template, jsonify
from backend.models.data_model import PortfolioModel

page_bp = Blueprint('pages', __name__)

@page_bp.route('/')
def home():
    """Renders the main Home Page layout matching the reference design."""
    return render_template('home.html', active_page='home')

@page_bp.route('/about')
def about():
    """Renders the About page."""
    return render_template('about.html', active_page='about')

@page_bp.route('/projects')
def projects():
    """Renders the Projects showcase page."""
    projects_list = PortfolioModel.get_projects()
    return render_template('projects.html', active_page='projects', projects=projects_list)

@page_bp.route('/certification')
def certification():
    """Renders the Certification page."""
    certifications_list = PortfolioModel.get_certifications()
    return render_template('certification.html', active_page='certification', certifications=certifications_list)

@page_bp.route('/skills')
def skills():
    """Renders the Skills page."""
    skills_list = PortfolioModel.get_skills()
    return render_template('skills.html', active_page='skills', skills=skills_list)

@page_bp.route('/achievements')
def achievements():
    """Renders the Achievements page."""
    achievements_list = PortfolioModel.get_achievements()
    return render_template('achievements.html', active_page='achievements', achievements=achievements_list)

@page_bp.route('/contact')
def contact():
    """Renders the Contact Form page."""
    return render_template('contact.html', active_page='contact')

# REST API endpoints for dynamic portfolio data
@page_bp.route('/api/projects', methods=['GET'])
def get_projects_api():
    return jsonify({'success': True, 'data': PortfolioModel.get_projects()})

@page_bp.route('/api/certifications', methods=['GET'])
def get_certifications_api():
    return jsonify({'success': True, 'data': PortfolioModel.get_certifications()})

@page_bp.route('/api/skills', methods=['GET'])
def get_skills_api():
    return jsonify({'success': True, 'data': PortfolioModel.get_skills()})

@page_bp.route('/api/achievements', methods=['GET'])
def get_achievements_api():
    return jsonify({'success': True, 'data': PortfolioModel.get_achievements()})
