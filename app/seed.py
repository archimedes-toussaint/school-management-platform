from app import create_app

from app.seeders.run_all import run_seeders


app = create_app("development")


with app.app_context():

    run_seeders()

    print("Database seeded successfully.")