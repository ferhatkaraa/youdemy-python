from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from ..forms import UpdateProfileForm
from ..models.video import Video
from ..models.enrollment import Enrollment
from ..models.progress import Progress
from ..models.notification import Notification, NotificationDelivery
from ..extensions import db
from datetime import datetime, timedelta

bp = Blueprint('student', __name__, url_prefix='/student')

@bp.route('/library')
@login_required
def library():
    enrollments = Enrollment.query.filter_by(user_id=current_user.id).all()
    courses = [en.course for en in enrollments if en.course and en.course.status == 'active']
    enrollments_map = {en.course_id: en for en in enrollments}
    # also provide discovery: active courses not enrolled
    from ..models.course import Course
    discovered = Course.query.filter(Course.status == 'active', Course.is_visible == True).all()
    discovered = [c for c in discovered if c.id not in enrollments_map]
    # compute per-course progress percentage for current user
    from ..models.progress import Progress
    course_progress_map = {}
    for en in enrollments:
        course = en.course
        if not course:
            continue
        total_videos = len(course.videos)
        if total_videos == 0:
            course_progress_map[course.id] = 0.0
            continue
        completed = 0
        for v in course.videos:
            p = Progress.query.filter_by(user_id=current_user.id, video_id=v.id).first()
            if p and p.is_completed:
                completed += 1
        pct = round((completed / total_videos) * 100, 1)
        course_progress_map[course.id] = pct

    return render_template('student/library.html', courses=courses, enrollments=enrollments, enrollments_map=enrollments_map, discovered=discovered, course_progress_map=course_progress_map)

@bp.route('/watch/<int:video_id>')
@login_required
def watch(video_id):
    video = Video.query.get_or_404(video_id)
    # ensure visibility and course status
    if video.course.status != 'active' or not getattr(video, 'is_visible', True) or not getattr(video.section, 'is_visible', True) or not getattr(video.course, 'is_visible', True):
        flash('Video şu anda erişilebilir değil.', 'warning')
        return redirect(url_for('student.library'))
    progress = Progress.query.filter_by(user_id=current_user.id, video_id=video.id).first()
    return render_template('student/watch.html', video=video, progress=progress)


@bp.route('/course/<int:course_id>')
@login_required
def course_detail_student(course_id):
    # only enrolled students can view
    en = Enrollment.query.filter_by(user_id=current_user.id, course_id=course_id).first()
    if not en:
        flash('Bu derse erişiminiz yok. Önce satın almanız gerek.', 'warning')
        return redirect(url_for('student.library'))
    course = en.course
    if not course or course.status != 'active' or not getattr(course, 'is_visible', True):
        flash('Ders mevcut değil.', 'warning')
        return redirect(url_for('student.library'))
    sections = [s for s in course.sections if getattr(s, 'is_visible', True)]
    videos = [v for v in course.videos if getattr(v, 'is_visible', True) and (v.section_id is None or getattr(v.section, 'is_visible', True))]
    unsectioned_videos = [v for v in videos if v.section_id is None]
    sectioned_videos = [v for v in videos if v.section_id is not None]
    # compute course progress
    from ..models.progress import Progress
    total_videos = len(videos)
    completed = 0
    for v in videos:
        p = Progress.query.filter_by(user_id=current_user.id, video_id=v.id).first()
        if p and p.is_completed:
            completed += 1
    pct = round((completed / (total_videos or 1)) * 100, 1)
    return render_template(
        'student/course_detail.html',
        course=course,
        sections=sections,
        videos=videos,
        unsectioned_videos=[v for v in videos if v.section_id is None],
        pct=pct,
        enrollment=en,
    )


@bp.route('/purchase/<int:course_id>', methods=['POST'])
@login_required
def purchase(course_id):
    from ..models.course import Course
    course = Course.query.get_or_404(course_id)
    # prevent double enroll
    existing = Enrollment.query.filter_by(user_id=current_user.id, course_id=course.id).first()
    if existing:
        flash('Zaten bu derse kayıtlısınız.', 'info')
        return redirect(url_for('student.library'))
    # simulate payment for paid courses
    price = course.price if course.is_paid else 0.0
    enrollment = Enrollment(user_id=current_user.id, course_id=course.id, price_paid=price)
    db.session.add(enrollment)
    db.session.commit()
    flash('Derse başarıyla kayıt oldunuz.', 'success')
    return redirect(url_for('student.library'))


@bp.route('/refund/<int:enrollment_id>', methods=['POST'])
@login_required
def refund(enrollment_id):
    en = Enrollment.query.get_or_404(enrollment_id)
    if en.user_id != current_user.id:
        flash('Bu işlem için yetkiniz yok.', 'danger')
        return redirect(url_for('student.library'))
    if not en.price_paid or en.price_paid <= 0:
        flash('Bu ders ücretli değil, iade gerekmiyor.', 'info')
        return redirect(url_for('student.library'))
    if (datetime.utcnow() - en.enrolled_at).days > 30:
        flash('İade süresi geçti.', 'warning')
        return redirect(url_for('student.library'))
    # ensure student has not completed course
    course = en.course
    from ..models.progress import Progress
    visible_videos = [v for v in course.videos if getattr(v, 'is_visible', True)]
    total_videos = len(visible_videos)
    completed = 0
    for v in visible_videos:
        p = Progress.query.filter_by(user_id=current_user.id, video_id=v.id).first()
        if p and p.is_completed:
            completed += 1
    pct = round((completed / (total_videos or 1)) * 100, 1)
    if pct >= 100:
        flash('Dersi tamamladığınız için iade edemezsiniz.', 'warning')
        return redirect(url_for('student.library'))
    # process refund (simulated): remove enrollment
    db.session.delete(en)
    db.session.commit()
    flash('İade işlemi başarılı. Ücret hesabınıza iade edildi (simüle).', 'success')
    return redirect(url_for('student.library'))


@bp.route('/notifications')
@login_required
def notifications():
    deliveries = NotificationDelivery.query.filter_by(user_id=current_user.id).order_by(NotificationDelivery.created_at.desc()).all()
    # eager load notifications
    notifs = []
    for d in deliveries:
        n = Notification.query.get(d.notification_id)
        notifs.append({'delivery': d, 'notification': n})
    return render_template('student/notifications.html', notifs=notifs)

@bp.route('/settings', methods=['GET', 'POST'])
@login_required
def settings():
    form = UpdateProfileForm(obj=current_user)
    if form.validate_on_submit():
        current_user.username = form.username.data.strip()
        current_user.email = form.email.data.strip().lower()
        current_user.avatar_url = form.avatar_url.data.strip() if form.avatar_url.data else current_user.avatar_url
        db.session.commit()
        flash('Profil güncellendi.', 'success')
        return redirect(url_for('student.settings'))
    return render_template('student/settings.html', form=form)
