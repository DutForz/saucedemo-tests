from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.inventory_container = (By.CLASS_NAME, "inventory_container")
    
    def is_loaded(self, timeout=30):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(self.inventory_container)
        ) is not None
    
    def get_url(self):
        return self.driver.current_url