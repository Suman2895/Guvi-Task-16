from Task_16.utils.config import EXPLICIT_WAIT_SECS
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Basepage:
    def __init__(self,driver):
        self.driver= driver
        self.wait= WebDriverWait(driver,EXPLICIT_WAIT_SECS)

    def open(self, url):
        self.driver.get(url)
        return self

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def is_visible(self, locator):
        element= self.visible(locator)
        return element