from backend.models.database import get_db

class ContactModel:
    @staticmethod
    def create(name, email, subject, message):
        """Inserts a new contact submission record into SQLite database."""
        db = get_db()
        cursor = db.cursor()
        cursor.execute(
            'INSERT INTO contacts (name, email, subject, message) VALUES (?, ?, ?, ?)',
            (name, email, subject, message)
        )
        db.commit()
        return cursor.lastrowid

    @staticmethod
    def get_all():
        """Fetches all contact submissions ordered by newest first."""
        db = get_db()
        cursor = db.cursor()
        cursor.execute('SELECT * FROM contacts ORDER BY created_at DESC')
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
