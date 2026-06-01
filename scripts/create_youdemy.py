from pathlib import Path

root = Path(__file__).resolve().parent.parent
files = {
    'run.py': "from app import create_app\n\napp = create_app()\n\nif __name__ == '__main__':\n    app.run(debug=True)\n",
    'config.py': "import os\n\nclass Config:\n    SECRET_KEY = os.environ.get('SECRET_KEY', 'change-me')\n    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///youdemy.db')\n    SQLALCHEMY_TRACK_MODIFICATIONS = False\n",
    'requirements.txt': "Flask\nFlask-Login\nFlask-SQLAlchemy\npython-dotenv\n",
    '.env.example': "SECRET_KEY=your-secret-key\nDATABASE_URL=sqlite:///youdemy.db\n",
    'app/__init__.py': "from flask import Flask\nfrom .extensions import db, login_manager\n\n\ndef create_app():\n    app = Flask(__name__)\n    app.config.from_object('config.Config')\n    db.init_app(app)\n    login_manager.init_app(app)\n\n    from .routes import main_routes, auth_routes, student_routes, teacher_routes, admin_routes\n    app.register_blueprint(main_routes.bp)\n    app.register_blueprint(auth_routes.bp)\n    app.register_blueprint(student_routes.bp)\n    app.register_blueprint(teacher_routes.bp)\n    app.register_blueprint(admin_routes.bp)\n\n    return app\n",
    'app/extensions.py': "from flask_sqlalchemy import SQLAlchemy\nfrom flask_login import LoginManager\n\n\ndb = SQLAlchemy()\nlogin_manager = LoginManager()\nlogin_manager.login_view = 'auth.login'\n",
    'app/models/__init__.py': "",
    'app/models/user.py': "from ..extensions import db\n\nclass User(db.Model):\n    id = db.Column(db.Integer, primary_key=True)\n    username = db.Column(db.String(80), unique=True, nullable=False)\n    email = db.Column(db.String(120), unique=True, nullable=False)\n",
    'app/models/course.py': "from ..extensions import db\n\nclass Course(db.Model):\n    id = db.Column(db.Integer, primary_key=True)\n    title = db.Column(db.String(200), nullable=False)\n    description = db.Column(db.Text, nullable=True)\n",
    'app/models/section.py': "from ..extensions import db\n\nclass Section(db.Model):\n    id = db.Column(db.Integer, primary_key=True)\n    title = db.Column(db.String(200), nullable=False)\n    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)\n",
    'app/models/video.py': "from ..extensions import db\n\nclass Video(db.Model):\n    id = db.Column(db.Integer, primary_key=True)\n    title = db.Column(db.String(200), nullable=False)\n    url = db.Column(db.String(300), nullable=False)\n    section_id = db.Column(db.Integer, db.ForeignKey('section.id'), nullable=False)\n",
    'app/models/enrollment.py': "from ..extensions import db\n\nclass Enrollment(db.Model):\n    id = db.Column(db.Integer, primary_key=True)\n    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)\n    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)\n",
    'app/models/progress.py': "from ..extensions import db\n\nclass Progress(db.Model):\n    id = db.Column(db.Integer, primary_key=True)\n    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)\n    video_id = db.Column(db.Integer, db.ForeignKey('video.id'), nullable=False)\n    completed = db.Column(db.Boolean, default=False)\n",
    'app/routes/__init__.py': "",
    'app/routes/main_routes.py': "from flask import Blueprint, render_template\n\n\nbp = Blueprint('main', __name__)\n\n@bp.route('/')\ndef index():\n    return render_template('index.html')\n",
    'app/routes/auth_routes.py': "from flask import Blueprint, render_template\n\n\nbp = Blueprint('auth', __name__, url_prefix='/auth')\n\n@bp.route('/login')\ndef login():\n    return render_template('auth/login.html')\n\n@bp.route('/register')\ndef register():\n    return render_template('auth/register.html')\n",
    'app/routes/student_routes.py': "from flask import Blueprint, render_template\n\n\nbp = Blueprint('student', __name__, url_prefix='/student')\n\n@bp.route('/library')\ndef library():\n    return render_template('student/library.html')\n\n@bp.route('/watch')\ndef watch():\n    return render_template('student/watch.html')\n\n@bp.route('/settings')\ndef settings():\n    return render_template('student/settings.html')\n",
    'app/routes/teacher_routes.py': "from flask import Blueprint, render_template\n\n\nbp = Blueprint('teacher', __name__, url_prefix='/teacher')\n\n@bp.route('/dashboard')\ndef dashboard():\n    return render_template('teacher/dashboard.html')\n",
    'app/routes/admin_routes.py': "from flask import Blueprint, render_template\n\n\nbp = Blueprint('admin', __name__, url_prefix='/admin')\n\n@bp.route('/panel')\ndef panel():\n    return render_template('admin/panel.html')\n",
    'app/utils/decorators.py': "from functools import wraps\nfrom flask import redirect, url_for\n\n# Placeholder decorators\ndef login_required(f):\n    return f\n",
    'app/utils/helpers.py': "def youtube_id_from_url(url):\n    return url\n\n# Placeholder progress percent\ndef progress_percent(completed, total):\n    return 0\n",
    'app/templates/base.html': "<!doctype html>\n<html lang=\"en\">\n<head>\n  <meta charset=\"utf-8\">\n  <title>YouDemy</title>\n  <link rel=\"stylesheet\" href=\"/static/css/style.css\">\n</head>\n<body>\n  <header><h1>YouDemy</h1></header>\n  <main>{% block content %}{% endblock %}</main>\n</body>\n</html>\n",
    'app/templates/index.html': "{% extends 'base.html' %}\n{% block content %}<h2>Welcome to YouDemy</h2>{% endblock %}\n",
    'app/templates/auth/login.html': "{% extends 'base.html' %}\n{% block content %}<h2>Login</h2>{% endblock %}\n",
    'app/templates/auth/register.html': "{% extends 'base.html' %}\n{% block content %}<h2>Register</h2>{% endblock %}\n",
    'app/templates/student/library.html': "{% extends 'base.html' %}\n{% block content %}<h2>Library</h2>{% endblock %}\n",
    'app/templates/student/watch.html': "{% extends 'base.html' %}\n{% block content %}<h2>Watch</h2>{% endblock %}\n",
    'app/templates/student/settings.html': "{% extends 'base.html' %}\n{% block content %}<h2>Settings</h2>{% endblock %}\n",
    'app/templates/teacher/dashboard.html': "{% extends 'base.html' %}\n{% block content %}<h2>Teacher Dashboard</h2>{% endblock %}\n",
    'app/templates/teacher/course_create.html': "{% extends 'base.html' %}\n{% block content %}<h2>Create Course</h2>{% endblock %}\n",
    'app/templates/teacher/course_detail.html': "{% extends 'base.html' %}\n{% block content %}<h2>Course Detail</h2>{% endblock %}\n",
    'app/templates/teacher/section_manage.html': "{% extends 'base.html' %}\n{% block content %}<h2>Manage Sections</h2>{% endblock %}\n",
    'app/templates/teacher/video_manage.html': "{% extends 'base.html' %}\n{% block content %}<h2>Manage Videos</h2>{% endblock %}\n",
    'app/templates/admin/panel.html': "{% extends 'base.html' %}\n{% block content %}<h2>Admin Panel</h2>{% endblock %}\n",
    'app/templates/admin/users.html': "{% extends 'base.html' %}\n{% block content %}<h2>Users</h2>{% endblock %}\n",
    'app/templates/admin/courses.html': "{% extends 'base.html' %}\n{% block content %}<h2>Courses</h2>{% endblock %}\n",
    'app/static/css/style.css': "body { font-family: Arial, sans-serif; margin: 0; padding: 0; }\nheader { background: #0a57ff; color: white; padding: 1rem; }\nmain { padding: 1rem; }\n",
    'app/static/js/player.js': "console.log('YouTube Player API placeholder');\n",
    'app/static/img/logo.svg': "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 100 100\"><text x=\"10\" y=\"55\" font-size=\"20\">YouDemy</text></svg>\n",
}

for path, content in files.items():
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding='utf-8')

print(f'Created {len(files)} files.')
