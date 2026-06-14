
from pages.base_page import BasePage
import allure

class ZenPage(BasePage):

    @allure.step("Получить текущий URL страницы")
    def get_current_url(self):
        return self.driver.current_url