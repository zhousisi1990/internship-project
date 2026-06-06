from pages.base_page import Page
from pages.settings_page import SettingsPage
from pages.my_profile_page import MyProfilePage
from pages.sign_in_page import SignInPage

class Application:
    def __init__(self, driver):
        self.page = Page(driver)
        self.sign_in_page = SignInPage(driver)
        self.my_profile_page = MyProfilePage(driver)
        self.settings_page = SettingsPage(driver)