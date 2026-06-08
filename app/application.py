from pages.base_page import Page
from pages.settings_page import SettingsPage
from pages.collapse_sidebar_page import CollapseSidebar
from pages.sign_in_page import SignInPage

class Application:
    def __init__(self, driver):
        self.page = Page(driver)
        self.sign_in_page = SignInPage(driver)
        self.my_profile_page = CollapseSidebar(driver)
        self.settings_page = SettingsPage(driver)