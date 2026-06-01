from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from ..forms import CourseForm, SectionForm, VideoForm
from ..utils.decorators import teacher_required
from ..models.course import Course
from ..models.section import Section
from ..models.video import Video
from ..models.notification import Notification, NotificationDelivery
from ..extensions import db
from ..utils.helpers import youtube_id_from_url
from ..models.section import Section
from ..models.video import Video

bp = Blueprint('teacher', __name__, url_prefix='/teacher')

@bp.route('/dashboard')
@login_required
@teacher_required
def dashboard():
    courses = Course.query.filter_by(teacher_id=current_user.id, status='active').all()
    return render_template('teacher/dashboard.html', courses=courses)

@bp.route('/course/new', methods=['GET', 'POST'])
@login_required
@teacher_required
def course_create():
    form = CourseForm()
    if form.validate_on_submit():
        course = Course(
            title=form.title.data.strip(),
            description=form.description.data.strip(),
            thumbnail_url=form.thumbnail_url.data.strip() or None,
            teacher_id=current_user.id,
            is_paid=form.is_paid.data,
            price=float(form.price.data) if form.price.data else None,
            language='tr',
            status='active'
        )
        db.session.add(course)
        db.session.commit()
        flash('Ders oluşturuldu.', 'success')
        return redirect(url_for('teacher.dashboard'))
    return render_template('teacher/course_create.html', form=form)

@bp.route('/course/<int:course_id>')
@login_required
@teacher_required
def course_detail(course_id):
    course = Course.query.filter_by(id=course_id, teacher_id=current_user.id).first_or_404()
    sections = Section.query.filter_by(course_id=course.id).order_by(Section.order).all()
    videos = Video.query.filter_by(course_id=course.id).order_by(Video.order).all()
    return render_template('teacher/course_detail.html', course=course, sections=sections, videos=videos)


@bp.route('/course/<int:course_id>/notify', methods=['POST'])
@login_required
@teacher_required
def course_notify(course_id):
    course = Course.query.filter_by(id=course_id, teacher_id=current_user.id).first_or_404()
    message = request.form.get('message', '').strip()
    if not message:
        flash('Bildirim mesajı boş olamaz.', 'warning')
        return redirect(url_for('teacher.course_detail', course_id=course.id))
    notif = Notification(teacher_id=current_user.id, course_id=course.id, message=message)
    db.session.add(notif)
    db.session.flush()
    # deliver to enrolled students
    from ..models.enrollment import Enrollment
    enrollments = Enrollment.query.filter_by(course_id=course.id).all()
    for en in enrollments:
        delivery = NotificationDelivery(notification_id=notif.id, user_id=en.user_id)
        db.session.add(delivery)
    db.session.commit()
    flash('Bildirim gönderildi.', 'success')
    return redirect(url_for('teacher.course_detail', course_id=course.id))


@bp.route('/course/<int:course_id>/toggle_visibility')
@login_required
@teacher_required
def toggle_course_visibility(course_id):
    course = Course.query.filter_by(id=course_id, teacher_id=current_user.id).first_or_404()
    course.is_visible = not bool(course.is_visible)
    db.session.commit()
    flash('Ders görünürlüğü güncellendi.', 'success')
    return redirect(url_for('teacher.course_detail', course_id=course.id))


@bp.route('/section/<int:section_id>/toggle_visibility')
@login_required
@teacher_required
def toggle_section_visibility(section_id):
    section = Section.query.get_or_404(section_id)
    if section.course.teacher_id != current_user.id:
        flash('Bu işlem için yetkiniz yok.', 'danger')
        return redirect(url_for('teacher.dashboard'))
    section.is_visible = not bool(section.is_visible)
    db.session.commit()
    flash('Konu görünürlüğü güncellendi.', 'success')
    return redirect(url_for('teacher.section_manage', course_id=section.course_id))


@bp.route('/video/<int:video_id>/toggle_visibility')
@login_required
@teacher_required
def toggle_video_visibility(video_id):
    video = Video.query.get_or_404(video_id)
    if video.course.teacher_id != current_user.id:
        flash('Bu işlem için yetkiniz yok.', 'danger')
        return redirect(url_for('teacher.dashboard'))
    video.is_visible = not bool(video.is_visible)
    db.session.commit()
    flash('Video görünürlüğü güncellendi.', 'success')
    return redirect(url_for('teacher.video_manage', course_id=video.course_id))

@bp.route('/course/<int:course_id>/sections', methods=['GET', 'POST'])
@login_required
@teacher_required
def section_manage(course_id):
    course = Course.query.filter_by(id=course_id, teacher_id=current_user.id).first_or_404()
    form = SectionForm()
    if form.validate_on_submit():
        section = Section(
            title=form.title.data.strip(),
            order=form.order.data,
            course_id=course.id
        )
        db.session.add(section)
        db.session.commit()
        flash('Konu eklendi.', 'success')
        return redirect(url_for('teacher.section_manage', course_id=course.id))
    sections = Section.query.filter_by(course_id=course.id).order_by(Section.order).all()
    return render_template('teacher/section_manage.html', course=course, form=form, sections=sections)

@bp.route('/course/<int:course_id>/videos', methods=['GET', 'POST'])
@login_required
@teacher_required
def video_manage(course_id):
    course = Course.query.filter_by(id=course_id, teacher_id=current_user.id).first_or_404()
    form = VideoForm()
    sections = [(0, 'Genel')] + [(section.id, section.title) for section in Section.query.filter_by(course_id=course.id).order_by(Section.order).all()]
    form.section_id.choices = sections
    if form.validate_on_submit():
        video = Video(
            course_id=course.id,
            section_id=form.section_id.data or None,
            title=form.title.data.strip(),
            youtube_url=form.youtube_url.data.strip(),
            youtube_id=youtube_id_from_url(form.youtube_url.data),
            order=form.order.data,
            duration_sec=form.duration_sec.data or None
        )
        db.session.add(video)
        db.session.commit()
        flash('Video eklendi.', 'success')
        return redirect(url_for('teacher.video_manage', course_id=course.id))
    videos = Video.query.filter_by(course_id=course.id).order_by(Video.order).all()
    return render_template('teacher/video_manage.html', course=course, form=form, videos=videos, sections=sections)
