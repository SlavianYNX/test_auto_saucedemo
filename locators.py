from selenium.webdriver.common.by import By


class AuthLocators:
    
    LOGO_PAGE = (By.XPATH,  "//div[@class='login_logo']")
    USERNAME_INPUT = (By.XPATH, "//input[@id='user-name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@id='password']")
    LOGIN_BUTTON = (By.XPATH, "//input[@id='login-button']")
    MESSAGE_ERROR = (By.XPATH, "//h3[contains(text(),'Epic sadface: Username and password do not match a')]")
    MESSAGE_ERROR_LOCKED = (By.XPATH, "//h3[contains(text(),'Epic sadface: Sorry, this user has been locked out.')]")
    MESSAGE_ERROR_CLEAR = (By.XPATH, "//h3[contains(text(),'Epic sadface: Username is required')]")
    
class InventoryLocators:
    
    CART = (By.XPATH, "//a[@class='shopping_cart_link']")
    INVENTORY_LIST = (By.XPATH, "//div[@id='inventory_container']//div//div[@id='inventory_container']")
    ADD_TO_CART_BUTTON = (By.XPATH, "//button[@id='add-to-cart-sauce-labs-backpack']")
    SAUCE_BACKPACK = (By.XPATH, "//div[normalize-space()='Sauce Labs Backpack']")
    REMOVE_CART_BUTTON = (By.XPATH, "//button[@id='remove-sauce-labs-backpack']")