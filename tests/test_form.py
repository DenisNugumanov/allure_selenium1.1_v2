import pytest
import allure
from pages.login_page import LoginPage


@allure.epic("Авторизация на сайте")
@allure.feature("Логин")
class TestLogin:
    """Тесты для проверки авторизации"""

    @allure.story("Успешная авторизация")
    @allure.title("Тест успешного входа в систему")
    @allure.description("""
        Тест проверяет успешную авторизацию пользователя:
        1. Открытие страницы логина
        2. Ввод корректных учетных данных (tomsmith / SuperSecretPassword!)
        3. Нажатие кнопки входа
        4. Проверка успешного входа через flash-сообщение, кнопку logout и URL
    """)
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.tag("smoke", "positive", "login")
    @allure.link("https://the-internet.herokuapp.com/login", name="Test URL")
    def test_successful_login(self, login_page: LoginPage):
        """Тест успешного входа"""
        # Используем цепочку методов Page Object
        (login_page
         .open()
         .login("tomsmith", "SuperSecretPassword!")
         .verify_successful_login())

        # Дополнительная проверка: убеждаемся, что flash сообщение не содержит ошибку
        flash_message = login_page.get_flash_message()
        assert "invalid" not in flash_message.lower(), \
            "Flash message contains error text despite successful login"

    @allure.story("Неудачная авторизация")
    @allure.title("Тест неудачного входа с неверными учетными данными")
    @allure.description("""
        Тест проверяет поведение системы при неудачной авторизации:
        1. Открытие страницы логина
        2. Ввод некорректных учетных данных
        3. Нажатие кнопки входа
        4. Проверка сообщения об ошибке и что мы остались на странице логина
    """)
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("negative", "login", "invalid_credentials")
    def test_unsuccessful_login(self, login_page: LoginPage):
        """Тест неудачного входа"""
        # Используем Page Object для теста неудачного входа
        (login_page
         .open()
         .login("Denis", "HGFhgh3434")
         .verify_unsuccessful_login())

    @allure.story("Проверка сообщений об ошибках")
    @allure.title("Тест проверки сообщения об ошибке при пустых полях")
    @allure.description("""
        Тест проверяет, что при попытке входа с пустыми полями
        отображается соответствующее сообщение об ошибке
    """)
    @allure.severity(allure.severity_level.MINOR)
    def test_empty_credentials_login(self, login_page: LoginPage):
        """Тест с пустыми учетными данными"""
        login_page.open()

        with allure.step("Попытка входа с пустыми полями"):
            login_page.click_login()

        with allure.step("Проверка сообщения об ошибке"):
            flash_message = login_page.get_flash_message()
            allure.attach(flash_message, name="Error message",
                          attachment_type=allure.attachment_type.TEXT)
            assert "Your username is invalid!" in flash_message or \
                   "username" in flash_message.lower()

    @allure.story("Проверка сообщений об ошибках")
    @allure.title("Тест проверки сообщения об ошибке при неверном пароле")
    @allure.description("""
        Тест проверяет, что при вводе верного логина и неверного пароля
        отображается сообщение об ошибке
    """)
    def test_invalid_password_login(self, login_page: LoginPage):
        """Тест с неверным паролем"""
        login_page.open()

        with allure.step("Вход с неверным паролем"):
            login_page.enter_username("tomsmith")
            login_page.enter_password("WrongPassword123")
            login_page.click_login()

        with allure.step("Проверка сообщения об ошибке"):
            flash_message = login_page.get_flash_message()
            allure.attach(flash_message, name="Error message",
                          attachment_type=allure.attachment_type.TEXT)
            assert "Your password is invalid!" in flash_message