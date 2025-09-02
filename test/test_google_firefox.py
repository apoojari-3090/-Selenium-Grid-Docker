from selenium import webdriver

GRID_URL = "http://selenium-hub:4444/wd/hub"

def test_google_on_firefox():
    options = webdriver.FirefoxOptions()
    driver = webdriver.Remote(command_executor=GRID_URL, options=options)
    driver.get("https://www.google.com")
    assert "Google" in driver.title
    driver.quit()
