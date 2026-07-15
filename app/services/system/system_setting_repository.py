from app.repositories.system.system_setting_repository import (
    SystemSettingRepository
)


class SystemSettingService:

    def __init__(self):

        self.repository = SystemSettingRepository()

    def get(self, key, default=None):

        setting = self.repository.get(key)

        if not setting:
            return default

        return setting.setting_value

    def set(self, key, value):

        setting = self.repository.get(key)

        if setting:

            setting.setting_value = value

            self.repository.update(setting)

        return setting