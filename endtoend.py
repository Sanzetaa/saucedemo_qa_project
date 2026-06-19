from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()


driver.get("https://www.saucedemo.com/")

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

product_image = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CLASS_NAME, "inventory_item_img"))
)
product_image.click()

add_to_cart_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "add-to-cart"))
)
add_to_cart_button.click()

cart_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
)
cart_button.click()

checkout_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "checkout"))
)
checkout_button.click()

firstname_input = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "first-name"))
)
firstname_input.send_keys("Justin")

lastname_input = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "last-name"))
)
lastname_input.send_keys("Bieber")

zippostalcode_input = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "postal-code"))
)
zippostalcode_input.send_keys("ghikl")

continue_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "continue"))
)
continue_button.click()

finish_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "finish"))
)
finish_button.click()

backhome_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "back-to-products"))
)
backhome_button.click()


# time.sleep(5)


driver.quit()
