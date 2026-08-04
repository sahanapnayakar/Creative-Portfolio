from backend.models.database import get_db

class PortfolioModel:
    @staticmethod
    def get_projects():
        """Returns list of projects stored in SQLite database."""
        db = get_db()
        cursor = db.cursor()
        cursor.execute('SELECT * FROM projects')
        return [dict(row) for row in cursor.fetchall()]

    @staticmethod
    def get_certifications():
        """Returns list of certifications stored in SQLite database."""
        db = get_db()
        cursor = db.cursor()
        cursor.execute('SELECT * FROM certifications')
        return [dict(row) for row in cursor.fetchall()]

    @staticmethod
    def get_skills():
        """Returns categorized list of skills stored in SQLite database."""
        db = get_db()
        cursor = db.cursor()
        cursor.execute('SELECT * FROM skills')
        return [dict(row) for row in cursor.fetchall()]

    @staticmethod
    def get_achievements():
        """Returns list of achievements stored in SQLite database."""
        db = get_db()
        cursor = db.cursor()
        cursor.execute('SELECT * FROM achievements')
        return [dict(row) for row in cursor.fetchall()]
