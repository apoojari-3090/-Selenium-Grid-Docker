import pytest
from selenium import webdriver

GRID_URL = "http://selenium-hub:4444/wd/hub"

@pytest.mark.parametrize("browser", ["chrome", "firefox"])
def test_example(browser):
    if browser == "chrome":
        options = webdriver.ChromeOptions()
    else:
        options = webdriver.FirefoxOptions()

    driver = webdriver.Remote(command_executor=GRID_URL, options=options)
    driver.get("https://google.com")
    assert "Google" in driver.title
    driver.quit()
