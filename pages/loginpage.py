from Task_16.pages.basepage import Basepage
from selenium.webdriver.common.by import By

class LoginPage(Basepage):
    POPULATION_XPATH= (By.XPATH,"//div[@class='counter-ticker is-size-2-mobile']")

    def get_population_count(self):
        population_element= self.is_visible(self.POPULATION_XPATH)
        return population_element.text.strip()