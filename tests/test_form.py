import pytest
import allure
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    # Selenium Manager will auto-download the appropriate driver
    options = Options()
    options.add_argument("--headless")  # run without UI
    options.add_argument("--no-sandbox")  # required in many CI environments
    options.add_argument("--disable-dev-shm-usage")  # overcome limited /dev/shm size on Linux

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


# 1. Тест успешного входа
@allure.epic("Авторизация на сайте")
@allure.feature("Логин")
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
def test_successful_login(driver):
    with allure.step("Открыть страницу авторизации"):
        driver.get("https://the-internet.herokuapp.com/login")

    with allure.step("Ввести имя пользователя"):
        text_input = driver.find_element(By.ID, "username")
        text_input.clear()
        text_input.send_keys("tomsmith")
        allure.attach("tomsmith", name="Username", attachment_type=allure.attachment_type.TEXT)

    with allure.step("Ввести пароль"):
        password_input = driver.find_element(By.ID, "password")
        password_input.clear()
        password_input.send_keys("SuperSecretPassword!")
        allure.attach("********", name="Password", attachment_type=allure.attachment_type.TEXT)

    with allure.step("Нажать кнопку входа"):
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()

    with allure.step("Проверить успешную авторизацию"):
        flash_message = driver.find_element(By.ID, "flash")
        logout_button = driver.find_element(By.CSS_SELECTOR, "a.button.secondary.radius")

        allure.attach(flash_message.text, name="Flash message", attachment_type=allure.attachment_type.TEXT)

        assert "You logged into a secure area!" in flash_message.text
        assert logout_button.is_displayed()
        assert "/secure" in driver.current_url


# 2. Тест неудачного входа
@allure.epic("Авторизация на сайте")
@allure.feature("Логин")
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
def test_unsuccessful_login(driver):
    with allure.step("Открыть страницу авторизации"):
        driver.get("https://the-internet.herokuapp.com/login")

    with allure.step("Ввести неверное имя пользователя"):
        text_input = driver.find_element(By.ID, "username")
        text_input.clear()
        text_input.send_keys("Denis")
        allure.attach("Denis", name="Invalid Username", attachment_type=allure.attachment_type.TEXT)

    with allure.step("Ввести неверный пароль"):
        password_input = driver.find_element(By.ID, "password")
        password_input.clear()
        password_input.send_keys("HGFhgh3434")
        allure.attach("HGFhgh3434", name="Invalid Password", attachment_type=allure.attachment_type.TEXT)

    with allure.step("Нажать кнопку входа"):
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()

    with allure.step("Проверить сообщение об ошибке"):
        flash_message = driver.find_element(By.ID, "flash")
        allure.attach(flash_message.text, name="Error message", attachment_type=allure.attachment_type.TEXT)

        assert "Your username is invalid!" in flash_message.text
        assert "/login" in driver.current_url