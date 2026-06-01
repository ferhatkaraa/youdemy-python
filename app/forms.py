from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, SelectField, TextAreaField, DecimalField, IntegerField
from wtforms.validators import DataRequired, EqualTo, Length, Optional, URL, NumberRange, Regexp

email_regex = Regexp(
    r'^[^@\s]+@[^@\s]+\.[^@\s]+$',
    message='Geçerli bir email adresi giriniz.'
)


class LoginForm(FlaskForm):
    email = StringField('Email veya Kullanıcı adı', validators=[DataRequired(), Length(max=120)])
    password = PasswordField('Şifre', validators=[DataRequired(), Length(min=6)])
    remember = BooleanField('Beni hatırla')
    submit = SubmitField('Giriş Yap')


class RegisterForm(FlaskForm):
    username = StringField('Kullanıcı adı', validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField('Email', validators=[DataRequired(), email_regex, Length(max=120)])
    password = PasswordField('Şifre', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Şifre tekrar', validators=[DataRequired(), EqualTo('password')])
    role = SelectField('Rol', choices=[('student', 'Öğrenci'), ('teacher', 'Öğretmen')], default='student')
    submit = SubmitField('Kayıt Ol')


class CourseForm(FlaskForm):
    title = StringField('Ders Başlığı', validators=[DataRequired(), Length(max=200)])
    description = TextAreaField('Açıklama', validators=[Optional(), Length(max=1000)])
    thumbnail_url = StringField('Kapak URL', validators=[Optional(), URL()])
    is_paid = BooleanField('Ücretli ders')
    price = DecimalField('Fiyat', validators=[Optional(), NumberRange(min=0)], places=2)
    submit = SubmitField('Dersi Kaydet')


class SectionForm(FlaskForm):
    title = StringField('Konu Başlığı', validators=[DataRequired(), Length(max=200)])
    order = IntegerField('Sıra', validators=[DataRequired()])
    submit = SubmitField('Konu Oluştur')


class VideoForm(FlaskForm):
    title = StringField('Video Başlığı', validators=[DataRequired(), Length(max=200)])
    youtube_url = StringField('YouTube URL', validators=[DataRequired(), URL()])
    section_id = SelectField('Konu', coerce=int, validators=[Optional()])
    order = IntegerField('Sıra', validators=[DataRequired()])
    duration_sec = IntegerField('Süre (sn)', validators=[Optional(), NumberRange(min=1)])
    submit = SubmitField('Videoyu Ekle')


class UpdateProfileForm(FlaskForm):
    username = StringField('Kullanıcı adı', validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField('Email', validators=[DataRequired(), email_regex, Length(max=120)])
    avatar_url = StringField('Profil Resmi URL', validators=[Optional(), URL()])
    submit = SubmitField('Profili Güncelle')
