from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import selenium.common.exceptions 
import time

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/inventory.html")

driver.maximize_window()

username_input = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "user-name"))
)
username_input.send_keys("standard_user")

password_input = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "password"))
)
password_input.send_keys("secret_sauce")

login_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "login-button"))
)
login_button.click()

openmenu_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn")))
openmenu_button.click()

about_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "about_sidebar_link"))
)
about_button.click()

driver.get("https://www.saucedemo.com/inventory.html")

openmenu_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "react-burger-menu-btn"))
)
openmenu_button.click()

print(driver.current_url)

logout_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
)
logout_button.click()



time.sleep(5)

driver.quit()

