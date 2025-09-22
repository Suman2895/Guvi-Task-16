from Task_16.pages.loginpage import LoginPage
from Task_16.utils.config import BASE_URL
import time

def test_population(driver):
    page = LoginPage(driver)
    page.open(BASE_URL)

    print("\nPress CTRL+C to stop population tracking...\n")

    try:
        while True:
                count = page.get_population_count()
                print("Current Population:", count)
                time.sleep(1)

    except KeyboardInterrupt:
        print("\nStopped by user (CTRL+C).")