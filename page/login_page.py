from page.base_page import BasePage
from data import DataUser
from locators import AuthLocators


class LoginPage(BasePage):

    def login_user_ok(self):
        self.send_to_field(AuthLocators.USERNAME_INPUT, DataUser.login)
        self.send_to_field(AuthLocators.PASSWORD_INPUT, DataUser.password)
        self.click_button(AuthLocators.LOGIN_BUTTON)
        
    def password_user_invalid(self):
        self.send_to_field(AuthLocators.USERNAME_INPUT, DataUser.login)
        self.send_to_field(AuthLocators.PASSWORD_INPUT, DataUser.invalid_password)
        self.click_button(AuthLocators.LOGIN_BUTTON)
        
    def login_locked_user(self):
        self.send_to_field(AuthLocators.USERNAME_INPUT, DataUser.blockin_user)
        self.send_to_field(AuthLocators.PASSWORD_INPUT, DataUser.password)
        self.click_button(AuthLocators.LOGIN_BUTTON)
        
    def username_clear_field(self):
        self.send_to_field(AuthLocators.USERNAME_INPUT, "")
        self.send_to_field(AuthLocators.PASSWORD_INPUT, "")
        self.click_button(AuthLocators.LOGIN_BUTTON)
        
    def login_glitch_user(self):
        self.send_to_field(AuthLocators.USERNAME_INPUT, DataUser.glitch_user)
        self.send_to_field(AuthLocators.PASSWORD_INPUT, DataUser.password)
        self.click_button(AuthLocators.LOGIN_BUTTON)
        

