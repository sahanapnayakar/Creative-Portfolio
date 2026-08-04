import sqlite3
from flask import current_app, g

DATABASE_FILE = 'database.db'

def get_db():
    """Returns the current SQLite database connection stored in Flask application context."""
    db = getattr(g, '_database', None)
    if db is None:
        db_path = current_app.config.get('DATABASE', DATABASE_FILE)
        db = g._database = sqlite3.connect(db_path)
        db.row_factory = sqlite3.Row
    return db

def close_db(exception=None):
    """Closes the database connection at the end of request context."""
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def init_db(app):
    """Initializes schema and populates seed data for portfolio sections."""
    with app.app_context():
        db = get_db()
        cursor = db.cursor()

        # Contact Form Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                subject TEXT,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Projects Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                category TEXT,
                technologies TEXT,
                image_url TEXT,
                link TEXT
            )
        ''')

        # Certifications Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS certifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                issuer TEXT NOT NULL,
                issue_date TEXT,
                credential_id TEXT,
                icon_class TEXT
            )
        ''')

        # Skills Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS skills (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                proficiency INTEGER DEFAULT 90
            )
        ''')

        # Achievements Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS achievements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                year TEXT
            )
        ''')

        db.commit()
        seed_initial_data(db)

def seed_initial_data(db):
    """Populates default portfolio records if tables are empty."""
    cursor = db.cursor()

    # Seed Projects
    cursor.execute('SELECT COUNT(*) as count FROM projects')
    if cursor.fetchone()['count'] == 0:
        projects_data = [
            ("Creative Portfolio Web App", "Full-stack portfolio featuring aesthetic warm-beige UI, Flask REST API, and SQLite database storage.", "Web Development", "Python, Flask, SQLite, HTML5, CSS3, JavaScript", "https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=800&q=80", "#"),
            ("Smart Analytics Dashboard", "Interactive data visualization portal with real-time metrics, custom widgets, and CSV export capabilities.", "Data Engineering", "Python, Pandas, JavaScript, Chart.js", "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=800&q=80", "#"),
            ("E-Commerce REST API Engine", "Scalable backend service powering order processing, inventory sync, and secure authentication.", "Backend Development", "Python, Flask, REST API, SQLite, JWT", "https://images.unsplash.com/photo-1556742049-0a67e517a696?auto=format&fit=crop&w=800&q=80", "#"),
            ("UI/UX Design System Component Library", "Modern design tokens, accessible UI components, and fluid layout guidelines for web apps.", "UI/UX Design", "Figma, CSS3 Grid, Flexbox, JavaScript", "https://images.unsplash.com/photo-1507238691740-187a5b1d37b8?auto=format&fit=crop&w=800&q=80", "#")
        ]
        cursor.executemany(
            'INSERT INTO projects (title, description, category, technologies, image_url, link) VALUES (?, ?, ?, ?, ?, ?)',
            projects_data
        )

    # Seed Certifications
    cursor.execute('SELECT COUNT(*) as count FROM certifications')
    if cursor.fetchone()['count'] == 0:
        cert_data = [
            ("Full Stack Web Development Professional", "Coursera / Meta", "2025", "META-FS-9821", "fas fa-code"),
            ("Python & Flask RESTful API Mastery", "Udemy Academy", "2024", "UC-883921-PY", "fab fa-python"),
            ("UI/UX Design & Aesthetic Systems", "Google Career Certificates", "2024", "GCC-UX-4412", "fas fa-paint-brush"),
            ("Database Management & SQL Fundamentals", "Oracle University", "2023", "ORCL-DB-1002", "fas fa-database")
        ]
        cursor.executemany(
            'INSERT INTO certifications (title, issuer, issue_date, credential_id, icon_class) VALUES (?, ?, ?, ?, ?)',
            cert_data
        )

    # Seed Skills
    cursor.execute('SELECT COUNT(*) as count FROM skills')
    if cursor.fetchone()['count'] == 0:
        skills_data = [
            ("HTML5 & Semantic Markup", "Frontend", 95),
            ("CSS3 Modern Layouts & Flexbox/Grid", "Frontend", 95),
            ("JavaScript ES6+ & Fetch API", "Frontend", 90),
            ("Responsive Web Design", "Frontend", 92),
            ("Python 3", "Backend", 90),
            ("Flask Framework", "Backend", 88),
            ("RESTful API Design", "Backend", 92),
            ("SQLite & Relational DBs", "Database", 85),
            ("Git & GitHub Version Control", "Tools", 90),
            ("uv / Virtual Environments", "Tools", 88)
        ]
        cursor.executemany(
            'INSERT INTO skills (name, category, proficiency) VALUES (?, ?, ?)',
            skills_data
        )

    # Seed Achievements
    cursor.execute('SELECT COUNT(*) as count FROM achievements')
    if cursor.fetchone()['count'] == 0:
        achievements_data = [
            ("Top Academic Excellence in Computer Science", "Graduated with honors, demonstrating top-tier coding performance and software architecture skills.", "2025"),
            ("Best UI/UX Design Award - National Hackathon", "Crafted an intuitive, high-converting digital interface evaluated by industry design leaders.", "2024"),
            ("Open Source Contributor & Technical Mentor", "Mentored 50+ junior developers in building REST APIs and full-stack web applications.", "2024"),
            ("100% On-Time Delivery for Client Projects", "Successfully architected and deployed web applications meeting strict quality benchmarks.", "2023")
        ]
        cursor.executemany(
            'INSERT INTO achievements (title, description, year) VALUES (?, ?, ?)',
            achievements_data
        )

    db.commit()
