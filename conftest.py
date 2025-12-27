import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--remote-debugging-port=9222")
    chrome_options.add_argument("--disable-software-rasterizer")
    
    # Для Docker используем системный Chrome
    chrome_options.binary_location = "/usr/bin/google-chrome"
    
    # Используем системный ChromeDriver в Docker
    service = Service(executable_path="/usr/bin/chromedriver")
    
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    yield driver
    
    try:
        if hasattr(driver, 'current_url'):
            allure.attach(driver.get_screenshot_as_png(), 
                         name="final_screenshot", 
                         attachment_type=allure.attachment_type.PNG)
    except Exception as e:
        print(f"Ошибка при создании финального скриншота: {e}")
    
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get('driver')
        if driver:
            try:
                allure.attach(driver.get_screenshot_as_png(), 
                             name="failure_screenshot", 
                             attachment_type=allure.attachment_type.PNG)
            except Exception as e:
                print(f"Ошибка при создании скриншота при падении: {e}")