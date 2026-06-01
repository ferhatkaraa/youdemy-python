from datetime import datetime
from ..extensions import db


class Enrollment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    enrolled_at = db.Column(db.DateTime, default=datetime.utcnow)
    # purchase metadata
    price_paid = db.Column(db.Float, nullable=True)
    refunded = db.Column(db.Boolean, default=False)
    refunded_at = db.Column(db.DateTime, nullable=True)
