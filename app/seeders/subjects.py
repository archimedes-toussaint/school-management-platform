from app.models.academic.subject import Subject
from app.seeders.base_seeder import BaseSeeder


class SubjectSeeder(BaseSeeder):

    def run(self):

        subjects = [

            "Mathematics",

            "English Language",

            "Science",

            "Social Studies",

            "Computing",

            "Career Technology",

            "Creative Arts and Design",

            "Religious and Moral Education",

            "Physical and Health Education",

            "French",

            "Ghanaian Language"

        ]

        for subject in subjects:

            if not Subject.query.filter_by(name=subject).first():

                self.add(

                    Subject(

                        name=subject

                    )

                )

        self.commit()