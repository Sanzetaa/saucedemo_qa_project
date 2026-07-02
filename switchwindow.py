from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
URL = "https://formy-project.herokuapp.com/switch-window"

driver.maximize_window()
driver.get(URL)


newtab_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "new-tab-button"))
)
newtab_button.click()

driver.switch_to.window(driver.window_handles[2])


autofill = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "autocomplete"))
)


time.sleep(5)

driver.quit()









