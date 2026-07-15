from flask import Flask

from config import config

from app.extensions import (
    db,
    migrate,
    jwt,
    mail,
    cache,
    cors,
    limiter,
    socketio,
    login_manager,
)


def create_app(environment):
    app = Flask(__name__)

    app.config.from_object(config[environment])

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    mail.init_app(app)
    cache.init_app(app)
    cors.init_app(app)
    limiter.init_app(app)
    login_manager.init_app(app)
    socketio.init_app(app)

    import app.auth.user_loader

    from app.auth.routes import auth_bp
    from app.admin.routes import admin_bp
    from app.teacher.routes import teacher_bp
    from app.student.routes import student_bp
    from app.parent.routes import parent_bp
    from app.core.navigation import inject_sidebar

    app.context_processor(inject_sidebar)

    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(teacher_bp)
    app.register_blueprint(student_bp)
    app.register_blueprint(parent_bp)

    return app