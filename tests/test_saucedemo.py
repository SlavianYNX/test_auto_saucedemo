from page.login_page import LoginPage
from page.base_page import BasePage
from page.inventory_page import InventoryPage
from locators import AuthLocators, InventoryLocators
from data import DataMessages, DataUrl, DataInventory
import allure

class TestLoginPage:

    @allure.title("Успешный логин (standard_user / secret_sauce)")
    def test_login_user_ok(self, driver):
        login_page = LoginPage(driver)
        base = BasePage(driver)
        login_page.login_user_ok()
        assert base.check_element(InventoryLocators.CART)
        assert base.check_element(InventoryLocators.INVENTORY_LIST)
        assert login_page.get_current_url() == DataUrl.inventory_url
     
    @allure.title("Логин с неверным паролем")   
    def test_error_password_user(self, driver):
        login_page = LoginPage(driver)
        base = BasePage(driver)
        login_page.password_user_invalid()
        assert login_page.get_current_url() == DataUrl.base_url
        assert login_page.check_element(AuthLocators.LOGO_PAGE)
        assert base.check_element(AuthLocators.MESSAGE_ERROR) 
        assert base.get_text_element(AuthLocators.MESSAGE_ERROR) == DataMessages.ERROR_PASSWORD
     
       
    @allure.title("Логин с заблокированным пользователем")
    def test_locked_out_user(self, driver):
        login_page = LoginPage(driver)
        base = BasePage(driver)
        login_page.login_locked_user()
        assert login_page.get_current_url() == DataUrl.base_url
        assert base.check_element(AuthLocators.MESSAGE_ERROR_LOCKED)
        assert base.get_text_element(AuthLocators.MESSAGE_ERROR_LOCKED) == DataMessages.ERROR_LOCKED
      
    @allure.title("Логин c пустыми полями")    
    def test_clear_username_field(self, driver):
        login_page = LoginPage(driver)
        base = BasePage(driver)
        login_page.username_clear_field()
        assert login_page.get_current_url() == DataUrl.base_url
        assert base.check_element(AuthLocators.MESSAGE_ERROR_CLEAR) 
        assert base.get_text_element(AuthLocators.MESSAGE_ERROR_CLEAR) == DataMessages.ERROR_CLEAR_LOGIN
        
    @allure.title("Логин пользователем performance_glitch_user проверить что страница открывается несмотря на возможные задержки")
    def test_login_glith_user(self, driver):
        login_page = LoginPage(driver)
        base = BasePage(driver)
        login_page.login_glith_user()
        assert login_page.get_current_url() == DataUrl.inventory_url
        assert base.check_element(InventoryLocators.CART)
        assert base.check_element(InventoryLocators.INVENTORY_LIST)
        
        
class TestInventoryPage:
    
    @allure.title("Добавить товар в корзину")
    def test_add_to_cart(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        base = BasePage(driver)
        login_page.login_user_ok()
        inventory_page.add_to_cart()
        assert inventory_page.get_current_url() == DataUrl.cart_url
        assert base.check_element(InventoryLocators.SAUCE_BACKPACK)
        assert base.get_text_element(InventoryLocators.SAUCE_BACKPACK) == DataInventory.SAUSE_BACKPACK_NAME
    
    @allure.title("Удалить товар из корзины")    
    def test_remove_from_cart(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        base = BasePage(driver)
        login_page.login_user_ok()
        inventory_page.remove_from_cart()
        assert inventory_page.get_current_url() == DataUrl.cart_url
        assert base.check_no_element(InventoryLocators.SAUCE_BACKPACK)