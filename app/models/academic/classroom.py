class Classroom(BaseModel):

    __tablename__ = "classrooms"

    name = db.Column(db.String(100), nullable=False)      # Primary 1A
    level = db.Column(db.Integer, nullable=False)         # 1–9
    stage = db.Column(db.String(20), nullable=False)      # Primary / JHS
    stream = db.Column(db.String(10), default="A")        # A, B, C...
    capacity = db.Column(db.Integer, default=40)

    class_teacher_id = db.Column(
        db.String(36),
        db.ForeignKey("teachers.id")
    )

    class_teacher = db.relationship("Teacher")