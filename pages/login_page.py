import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    # Локаторы
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH_MESSAGE = (By.ID, "flash")
    LOGOUT_BUTTON = (By.CSS_SELECTOR, "a.button.secondary.radius")

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открыть страницу авторизации")
    def open(self):
        """Открывает страницу логина"""
        self.driver.get("https://the-internet.herokuapp.com/login")
        return self

    @allure.step("Ввести имя пользователя: {username}")
    def enter_username(self, username: str):
        """Вводит имя пользователя"""
        username_field = self.wait.until(
            EC.presence_of_element_located(self.USERNAME_INPUT)
        )
        username_field.clear()
        username_field.send_keys(username)
        allure.attach(username, name="Username", attachment_type=allure.attachment_type.TEXT)
        return self

    @allure.step("Ввести пароль")
    def enter_password(self, password: str):
        """Вводит пароль"""
        password_field = self.driver.find_element(*self.PASSWORD_INPUT)
        password_field.clear()
        password_field.send_keys(password)
        allure.attach("********", name="Password", attachment_type=allure.attachment_type.TEXT)
        return self

    @allure.step("Нажать кнопку входа")
    def click_login(self):
        """Нажимает кнопку Login"""
        login_button = self.driver.find_element(*self.LOGIN_BUTTON)
        login_button.click()
        return self

    @allure.step("Выполнить вход с учетными данными: {username}")
    def login(self, username: str, password: str):
        """Комбинированный метод для входа"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return self

    @allure.step("Проверить успешный вход")
    def verify_successful_login(self):
        """Проверяет успешный вход"""
        flash_message = self.wait.until(
            EC.presence_of_element_located(self.FLASH_MESSAGE)
        )
        logout_button = self.driver.find_element(*self.LOGOUT_BUTTON)

        allure.attach(flash_message.text, name="Flash message",
                      attachment_type=allure.attachment_type.TEXT)

        assert "You logged into a secure area!" in flash_message.text, \
            "Flash message does not indicate successful login"
        assert logout_button.is_displayed(), "Logout button is not displayed"
        assert "/secure" in self.driver.current_url, \
            f"Current URL {self.driver.current_url} does not contain '/secure'"
        return self

    @allure.step("Проверить неудачный вход")
    def verify_unsuccessful_login(self):
        """Проверяет неудачный вход"""
        flash_message = self.wait.until(
            EC.presence_of_element_located(self.FLASH_MESSAGE)
        )

        allure.attach(flash_message.text, name="Error message",
                      attachment_type=allure.attachment_type.TEXT)

        assert "Your username is invalid!" in flash_message.text, \
            "Flash message does not contain expected error text"
        assert "/login" in self.driver.current_url, \
            f"Current URL {self.driver.current_url} does not contain '/login'"
        return self

    @allure.step("Получить текст flash сообщения")
    def get_flash_message(self) -> str:
        """Возвращает текст flash сообщения"""
        flash_message = self.wait.until(
            EC.presence_of_element_located(self.FLASH_MESSAGE)
        )
        return flash_message.text

    @allure.step("Проверить, что кнопка Logout отображается")
    def is_logout_button_displayed(self) -> bool:
        """Проверяет отображение кнопки Logout"""
        try:
            logout_button = self.driver.find_element(*self.LOGOUT_BUTTON)
            return logout_button.is_displayed()
        except:
            return False