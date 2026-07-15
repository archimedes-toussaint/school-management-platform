from app.seeders.roles import RoleSeeder
from app.seeders.subjects import SubjectSeeder
from app.seeders.academic import AcademicSeeder


def run_seeders():

    RoleSeeder().run()

    SubjectSeeder().run()

    AcademicSeeder().run()