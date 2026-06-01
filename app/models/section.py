from ..extensions import db

class Section(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    order = db.Column(db.Integer, nullable=False, default=0)
    is_visible = db.Column(db.Boolean, default=True)

    videos = db.relationship('Video', backref='section', lazy=True, order_by='Video.order')
