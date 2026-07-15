from app.models.system.system_setting import SystemSetting
from app.seeders.base_seeder import BaseSeeder


class SettingsSeeder(BaseSeeder):

    def run(self):

        settings = [

            ("General", "school_name", "University of Ghana Basic School"),

            ("General", "theme", "ug"),

            ("General", "timezone", "Africa/Accra"),

            ("PWA", "enabled", "true"),

            ("Canvas", "enabled", "true"),

            ("Gamification", "enabled", "true"),

            ("SMS", "provider", "arkesel"),

            ("SMS", "enabled", "true"),

            ("Email", "enabled", "true"),

            ("Security", "maintenance_mode", "false"),

            ("Security", "allow_registration", "false"),

            ("Attendance", "gps_enabled", "false"),

            ("Attendance", "biometric_enabled", "false"),

            ("Assessment", "allow_resubmission", "true"),

            ("Assessment", "auto_grade_mcq", "true"),

            ("Reports", "password_protect_pdf", "true")

        ]

        for category, key, value in settings:

            if not SystemSetting.query.filter_by(
                setting_key=key
            ).first():

                self.add(
                    SystemSetting(
                        category=category,
                        setting_key=key,
                        setting_value=value
                    )
                )

        self.commit()