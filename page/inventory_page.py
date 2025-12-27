from page.base_page import BasePage
from locators import InventoryLocators


class InventoryPage(BasePage):        
    
    def add_to_cart(self):
        self.click_button(InventoryLocators.ADD_TO_CART_BUTTON)
        self.click_button(InventoryLocators.CART)
        self.check_element(InventoryLocators.SAUCE_BACKPACK)
        
    def remove_from_cart(self):
        self.add_to_cart()
        self.click_button(InventoryLocators.REMOVE_CART_BUTTON)
        
        