from selenium.webdriver.chrome import webdriver

from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(10)
wait = WebDriverWait(driver, 15)

driver.get("https://the-internet.herokuapp.com/login")