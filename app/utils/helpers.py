import re
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash
from ..models.user import User
from ..extensions import db


def youtube_id_from_url(url):
    patterns = [
        r'(?:v=|v/|embed/|youtu\.be/)([A-Za-z0-9_-]{11})',
        r'youtube\.com/watch\?v=([A-Za-z0-9_-]{11})',
        r'youtu\.be/([A-Za-z0-9_-]{11})',
        r'youtube\.com/embed/([A-Za-z0-9_-]{11})',
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None


def progress_percent(completed, total):
    if not total:
        return 0
    return round((completed / total) * 100, 2)


def seed_admin():
    admin = User.query.filter_by(username='admin').first()
    if admin:
        return
    admin = User(
        username='admin',
        email='admin@youdemy.local',
        role='admin',
        is_approved=True,
        is_banned=False,
        avatar_url=None,
        google_id=None,
    )
    admin.set_password('admin123')
    db.session.add(admin)
    db.session.commit()
