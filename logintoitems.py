from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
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

# select_button = WebDriverWait(driver, 10).until(
#     EC.element_to_be_clickable((By.CLASS_NAME, "select_container"))
# )
# select_button.click()

select_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CLASS_NAME, "product_sort_container"))
)
select_button.click()


pricehightolow_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "product_sort_container"))
)
pricehightolow_button.click()

assert pricehightolow_button.text == "Price (high to low)"


jacketaddtocart_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-fleece-jacket"))
)
jacketaddtocart_button.click()


saucelabbagaddtocart_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
)
saucelabbagaddtocart_button.click()

bolttshirtaddtocart_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-bolt-t-shirt"))
)
bolttshirtaddtocart_button.click()

tshirtaddtocart_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "add-to-cart-test.allthethings()-t-shirt-(red)"))
)
tshirtaddtocart_button.click()

bikelightaddtocart_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-bike-light"))
)
bikelightaddtocart_button.click()

onesieaddtocart_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-onesie"))
)
onesieaddtocart_button.click()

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

time.sleep(5)

driver.quit()
