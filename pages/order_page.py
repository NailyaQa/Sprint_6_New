from pages.base_page import BasePage

from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class OrderPage(BasePage):

    @allure.step("Заполнить данные заказчика")
    def fill_customer_info(
            self,
            name,
            surname,
            address,
            metro,
            phone
    ):
        self.driver.find_element(
            *OrderPageLocators.NAME_FIELD
        ).send_keys(name)

        self.driver.find_element(
            *OrderPageLocators.SURNAME_FIELD
        ).send_keys(surname)

        self.driver.find_element(
            *OrderPageLocators.ADDRESS_FIELD
        ).send_keys(address)

        self.click_element(
            OrderPageLocators.METRO_FIELD
        )

        self.click_element(OrderPageLocators.metro_station(metro))

        self.driver.find_element(
            *OrderPageLocators.PHONE_FIELD
        ).send_keys(phone)

        self.click_element(
            OrderPageLocators.NEXT_BUTTON
        )

    @allure.step("Заполнить данные аренды")
    def fill_rent_info(self, comment):
        self.click_element(
            OrderPageLocators.DATE_FIELD
        )

        self.click_element(
            OrderPageLocators.ACTIVE_DAY
        )

        self.click_element(
            OrderPageLocators.RENTAL_PERIOD_FIELD
        )

        self.click_element(
            OrderPageLocators.THREE_DAYS_OPTION
        )

        self.click_element(
            OrderPageLocators.GREY_CHECKBOX
        )

        self.driver.find_element(
            *OrderPageLocators.COMMENT_FIELD
        ).send_keys(comment)

    @allure.step("Нажать кнопку Заказать")
    def submit_order(self):
        self.click_element(
        OrderPageLocators.ORDER_BUTTON
    )
        
    @allure.step("Подтвердить заказ")
    def confirm_order(self):
        self.wait_and_click(OrderPageLocators.CONFIRM_YES_BUTTON)
    
    @allure.step("Получить текст успешного оформления заказа")
    def get_success_header_text(self):
        return self.get_text(
            OrderPageLocators.SUCCESS_MODAL_HEADER
        )
    
    
   
    