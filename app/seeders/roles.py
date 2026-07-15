from app.models.authentication.role import Role
from app.seeders.base_seeder import BaseSeeder


class RoleSeeder(BaseSeeder):

    def run(self):

        roles = [

            ("SUPER_ADMIN", "Super Administrator"),

            ("ADMIN", "Administrator"),

            ("HEAD_TEACHER", "Head Teacher"),

            ("TEACHER", "Teacher"),

            ("CLASS_TEACHER", "Class Teacher"),

            ("STUDENT", "Student"),

            ("PARENT", "Parent"),

        ]

        for code, name in roles:

            if not Role.query.filter_by(code=code).first():

                self.add(

                    Role(

                        code=code,

                        name=name,

                        is_system=True

                    )

                )

        self.commit()