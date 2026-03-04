import pytest
import requests
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


@pytest.fixture
def driver():
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.epic('Авторизация')
@allure.feature('Позитивные тесты авторизации')
@allure.title('Успешная авторизация с валидным логином и паролем')
@allure.description('Проверка авторизации с валидными данными')
def test_successfull_login(driver):
    with allure.step('Открыть страницу авторизации'):
        driver.get("https://the-internet.herokuapp.com/login")

    with allure.step('Ввод валидных логина и пароля'):
        username_input = driver.find_element(By.ID, "username")
        username_input.clear()
        username_input.send_keys("tomsmith")
        password_input = driver.find_element(By.ID, "password")
        password_input.clear()
        password_input.send_keys("SuperSecretPassword!")

    with allure.step('Нажатие кнопки ввода'):
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()

    with allure.step('Проверка ответа об успешной авторизации'):
        flash_message = driver.find_element(By.ID, "flash")

        assert "You logged into a secure area!" in flash_message.text

@allure.epic('Авторизация')
@allure.feature('Негативные тесты авторизации')
@allure.title('Неуспешная авторизация с невалидным логином')
@allure.description('Проверка авторизации с невалидными данными')
def test_unsuccessful_login(driver):
    with allure.step('Открыть страницу авторизации'):
        driver.get("https://the-internet.herokuapp.com/login")

    with allure.step('Ввод невалидного логина и валидного пароля'):
        username_input = driver.find_element(By.ID, "username")
        username_input.clear()
        username_input.send_keys("toms")
        password_input = driver.find_element(By.ID, "password")
        password_input.clear()
        password_input.send_keys("SuperSecretPassword!")

    with allure.step('Нажатие кнопки ввода'):
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()

    with allure.step('Проверка ответа об ошибке'):
        flash_message = driver.find_element(By.ID, "flash")
        assert "Your username is invalid!" in flash_message.text
