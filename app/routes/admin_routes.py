from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required
from ..utils.decorators import admin_required
from ..models.user import User
from ..models.course import Course
from ..extensions import db

bp = Blueprint('admin', __name__, url_prefix='/admin')

@bp.route('/panel')
@login_required
@admin_required
def panel():
    users = User.query.all()
    courses = Course.query.all()
    return render_template('admin/panel.html', users=users, courses=courses)

@bp.route('/users')
@login_required
@admin_required
def users():
    users = User.query.order_by(User.created_at.desc()).all()
    return render_template('admin/users.html', users=users)

@bp.route('/courses')
@login_required
@admin_required
def courses():
    courses = Course.query.order_by(Course.created_at.desc()).all()
    return render_template('admin/courses.html', courses=courses)

@bp.route('/users/approve/<int:user_id>')
@login_required
@admin_required
def approve_user(user_id):
    user = User.query.get_or_404(user_id)
    user.is_approved = True
    db.session.commit()
    flash('Öğretmen onaylandı.', 'success')
    return redirect(url_for('admin.users'))

@bp.route('/users/ban/<int:user_id>')
@login_required
@admin_required
def ban_user(user_id):
    user = User.query.get_or_404(user_id)
    user.is_banned = not user.is_banned
    db.session.commit()
    flash('Kullanıcı ban durumu güncellendi.', 'info')
    return redirect(url_for('admin.users'))
