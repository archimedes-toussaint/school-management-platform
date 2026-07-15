from app.models.system.system_setting import SystemSetting
from app.repositories.base_repository import BaseRepository


class SystemSettingRepository(BaseRepository):

    def __init__(self):
        super().__init__(SystemSetting)

    def get(self, key):

        return SystemSetting.query.filter_by(
            setting_key=key
        ).first()

    def category(self, category):

        return SystemSetting.query.filter_by(
            category=category
        ).all()