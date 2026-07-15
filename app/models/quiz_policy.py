from app.extensions import db
from .base import BaseModel


class QuizPolicy(BaseModel):

    __tablename__ = "quiz_policies"

    quiz_id = db.Column(
        db.String(36),
        db.ForeignKey("quizzes.id"),
        nullable=False
    )

    fullscreen_required = db.Column(
        db.Boolean,
        default=True
    )

    prevent_copy = db.Column(
        db.Boolean,
        default=True
    )

    prevent_paste = db.Column(
        db.Boolean,
        default=True
    )

    prevent_right_click = db.Column(
        db.Boolean,
        default=True
    )

    auto_submit = db.Column(
        db.Boolean,
        default=True
    )

    max_tab_switches = db.Column(
        db.Integer,
        default=0
    )

    capture_browser_events = db.Column(
        db.Boolean,
        default=True
    )

    allow_resume = db.Column(
        db.Boolean,
        default=False
    )