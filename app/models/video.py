from datetime import datetime
from ..extensions import db

class Video(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    section_id = db.Column(db.Integer, db.ForeignKey('section.id'), nullable=True)
    title = db.Column(db.String(200), nullable=False)
    youtube_url = db.Column(db.String(300), nullable=False)
    youtube_id = db.Column(db.String(32), nullable=True)
    order = db.Column(db.Integer, nullable=False, default=0)
    duration_sec = db.Column(db.Integer, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_visible = db.Column(db.Boolean, default=True)
