from selenium.webdriver.common.by import By
from pages.base_page import Page

class MyProfilePage(Page):
    MY_PROFILE_BUTTON = (By.XPATH, '//a[contains(@class,"account_block-2")]')
    def click_on_settings(self):
        print("=== currentURL ===", self.driver.current_url)
        self.driver.get("https://soft.reelly.io")
        print("currentURL:", self.driver.current_url)
        print("if it has account_block:", "account_block-2" in self.driver.page_source)
        self.wait_until_clickable_click(*self.MY_PROFILE_BUTTON)
