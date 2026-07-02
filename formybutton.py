from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
url = "https://formy-project.herokuapp.com/"
driver.get(url)

driver.maximize_window()

buttons_link = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//a[@class='btn btn-lg'][normalize-space()='Buttons']"))
)
buttons_link.click()
assert "buttons"  in driver.current_url

driver.get("https://formy-project.herokuapp.com/")

datepicker_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//a[@class='btn btn-lg'][normalize-space()='Datepicker']"))
)
datepicker_button.click()

driver.get("https://formy-project.herokuapp.com/")

switchwindow_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//a[@class='btn btn-lg'][normalize-space()='Switch Window']"))
)
switchwindow_button.click()

opennewtab_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//button[@id='new-tab-button']"))
)
opennewtab_button.click()

driver.switch_to.window(driver.window_handles[1])

autocomplete_button = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, "//a[@class='btn btn-lg'][normalize-space()='Autocomplete']"))
)
autocomplete_button.click()

time.sleep(5)

driver.quit()



