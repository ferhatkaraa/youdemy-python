from datetime import datetime
from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_user, logout_user, current_user
from ..forms import LoginForm, RegisterForm
from ..extensions import db, oauth
from ..models.user import User

bp = Blueprint('auth', __name__, url_prefix='/auth')

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    form = LoginForm()
    if form.validate_on_submit():
        identifier = form.email.data.strip()
        user = User.query.filter(
            (User.email == identifier.lower()) | (User.username == identifier)
        ).first()
        if user and user.check_password(form.password.data):
            if user.is_banned and user.ban_until and user.ban_until > datetime.utcnow():
                flash('Hesabınız geçici olarak engellendi.', 'danger')
                return redirect(url_for('auth.login'))
            login_user(user, remember=form.remember.data)
            return redirect(request.args.get('next') or url_for('main.index'))
        flash('Geçersiz email/kullanıcı adı veya şifre.', 'danger')
    google_enabled = bool(current_app.config.get('GOOGLE_CLIENT_ID') and current_app.config.get('GOOGLE_CLIENT_SECRET'))
    return render_template('auth/login.html', form=form, google_enabled=google_enabled)

@bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    form = RegisterForm()
    if form.validate_on_submit():
        existing = User.query.filter((User.email == form.email.data.lower()) | (User.username == form.username.data)).first()
        if existing:
            flash('Bu kullanıcı adı veya email zaten kullanılıyor.', 'warning')
        else:
            user = User(
                username=form.username.data.strip(),
                email=form.email.data.strip().lower(),
                role=form.role.data,
                is_approved=(form.role.data == 'student'),
                is_banned=False,
            )
            user.set_password(form.password.data)
            db.session.add(user)
            db.session.commit()
            flash('Kayıt başarılı. Giriş yapabilirsiniz.', 'success')
            return redirect(url_for('auth.login'))
    return render_template('auth/register.html', form=form)

@bp.route('/logout')
def logout():
    logout_user()
    flash('Çıkış yapıldı.', 'info')
    return redirect(url_for('main.index'))

@bp.route('/google')
def google_login():
    try:
        google_client = oauth.google
    except AttributeError:
        flash('Google OAuth yapılandırılmadı. Lütfen GOOGLE_CLIENT_ID ve GOOGLE_CLIENT_SECRET ortam değişkenlerini ayarlayın ve uygulamayı yeniden başlatın.', 'warning')
        return redirect(url_for('auth.login'))
    redirect_uri = url_for('auth.google_callback', _external=True)
    return google_client.authorize_redirect(redirect_uri)

@bp.route('/google/callback')
def google_callback():
    try:
        google_client = oauth.google
    except AttributeError:
        flash('Google OAuth yapılandırılmadı. Giriş başarısız.', 'danger')
        return redirect(url_for('auth.login'))
    token = google_client.authorize_access_token()
    user_info = token.get('userinfo') or google_client.parse_id_token(token)
    if not user_info:
        flash('Google ile giriş başarısız oldu.', 'danger')
        return redirect(url_for('auth.login'))
    email = user_info.get('email').lower()
    user = User.query.filter_by(email=email).first()
    if user is None:
        user = User(
            username=email.split('@')[0],
            email=email,
            role='student',
            is_approved=True,
            google_id=user_info.get('sub'),
            avatar_url=user_info.get('picture'),
            is_banned=False,
        )
        db.session.add(user)
        db.session.commit()
    else:
        if not user.google_id:
            user.google_id = user_info.get('sub')
            user.avatar_url = user.avatar_url or user_info.get('picture')
            db.session.commit()
    login_user(user)
    flash('Google ile giriş yapıldı.', 'success')
    return redirect(url_for('main.index'))
