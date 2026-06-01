from datetime import datetime
from ..extensions import db

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    thumbnail_url = db.Column(db.String(300), nullable=True)
    teacher_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    is_paid = db.Column(db.Boolean, default=False)
    price = db.Column(db.Float, nullable=True)
    language = db.Column(db.String(5), default='tr')
    status = db.Column(db.String(20), default='active')
    is_visible = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    sections = db.relationship('Section', backref='course', lazy=True, order_by='Section.order')
    videos = db.relationship('Video', backref='course', lazy=True, order_by='Video.order')
    enrollments = db.relationship('Enrollment', backref='course', lazy=True)
