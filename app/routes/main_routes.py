from flask import Blueprint, render_template
from sqlalchemy import func
from ..models.course import Course
from ..models.enrollment import Enrollment

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    courses = (
        Course.query
        .filter(Course.status == 'active', Course.is_visible == True)
        .outerjoin(Enrollment)
        .group_by(Course.id)
        .order_by(func.count(Enrollment.id).desc(), Course.created_at.desc())
        .all()
    )
    return render_template('index.html', courses=courses)
