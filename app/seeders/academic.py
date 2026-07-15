from app.models.academic.classroom import Classroom
from app.seeders.base_seeder import BaseSeeder


class AcademicSeeder(BaseSeeder):

    def run(self):

        levels = [

            "Primary 1",

            "Primary 2",

            "Primary 3",

            "Primary 4",

            "Primary 5",

            "Primary 6",

            "JHS 1",

            "JHS 2",

            "JHS 3"

        ]

        for level in levels:

            if not Classroom.query.filter_by(name=level).first():

                self.add(

                    Classroom(

                        name=level

                    )

                )

        self.commit()