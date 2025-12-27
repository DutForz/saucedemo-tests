import os
import allure

def take_screenshot(driver, name):

    if not os.path.exists("allure-results"):
        os.makedirs("allure-results")
    
    screenshot_path = f"allure-results/{name}.png"
    driver.save_screenshot(screenshot_path)
    
    try:
        with open(screenshot_path, "rb") as f:
            allure.attach(f.read(), name=name, attachment_type=allure.attachment_type.PNG)
    except Exception as e:
        print(f"Ошибка при прикреплении скриншота к Allure: {e}")