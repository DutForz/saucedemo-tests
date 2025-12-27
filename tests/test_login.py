import pytest
import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.screenshot import take_screenshot

@allure.epic("Авторизация")
@allure.feature("Логин в систему")
class TestLogin:
    
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.driver = driver
        self.login_page = LoginPage(self.driver)
        self.login_page.open()
    
    @allure.title("Успешный логин")
    @allure.description("Проверка успешной авторизации стандартного пользователя")
    def test_successful_login(self):
        with allure.step("Ввод учетных данных стандартного пользователя"):
            self.login_page.login("standard_user", "secret_sauce")
        
        inventory_page = InventoryPage(self.driver)
        with allure.step("Проверка загрузки страницы товаров"):
            assert inventory_page.is_loaded(), "Страница товаров не загрузилась"
        with allure.step("Проверка корректного URL"):
            assert "inventory.html" in inventory_page.get_url(), f"Неверный URL: {inventory_page.get_url()}"
        
        take_screenshot(self.driver, "successful_login")
    
    @allure.title("Неверный пароль")
    @allure.description("Проверка сообщения об ошибке при вводе неверного пароля")
    def test_invalid_password(self):
        with allure.step("Ввод неверного пароля"):
            self.login_page.login("standard_user", "wrong_password")
        
        with allure.step("Проверка сообщения об ошибке"):
            error = self.login_page.get_error_message()
            assert "Username and password do not match" in error, f"Неожиданная ошибка: {error}"
        
        take_screenshot(self.driver, "invalid_password")
    
    @allure.title("Заблокированный пользователь")
    @allure.description("Проверка сообщения об ошибке при входе заблокированным пользователем")
    def test_locked_out_user(self):
        with allure.step("Вход заблокированным пользователем"):
            self.login_page.login("locked_out_user", "secret_sauce")
        
        with allure.step("Проверка сообщения о блокировке"):
            error = self.login_page.get_error_message()
            assert "Sorry, this user has been locked out" in error, f"Неожиданная ошибка: {error}"
        
        take_screenshot(self.driver, "locked_out_user")
    
    @allure.title("Пустые поля")
    @allure.description("Проверка сообщения об ошибке при попытке входа с пустыми полями")
    def test_empty_fields(self):
        with allure.step("Нажатие кнопки входа без заполнения полей"):
            self.driver.find_element(*self.login_page.login_button).click()
        
        with allure.step("Проверка сообщения о пустом поле"):
            error = self.login_page.get_error_message()
            assert "Username is required" in error, f"Неожиданная ошибка: {error}"
        
        take_screenshot(self.driver, "empty_fields")
    
    @allure.title("Performance glitch user")
    @allure.description("Проверка входа пользователя с задержками и корректности перехода")
    def test_performance_glitch_user(self):
        with allure.step("Вход пользователем с задержками"):
            self.login_page.login("performance_glitch_user", "secret_sauce")
        
        inventory_page = InventoryPage(self.driver)
        with allure.step("Проверка загрузки страницы товаров с увеличенным таймаутом"):
            assert inventory_page.is_loaded(timeout=30), "Страница товаров не загрузилась для пользователя с задержками"
        with allure.step("Проверка корректного URL"):
            assert "inventory.html" in inventory_page.get_url(), "Неверный URL после входа"
        
        take_screenshot(self.driver, "performance_glitch_user")