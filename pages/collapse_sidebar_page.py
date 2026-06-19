from selenium.webdriver.common.by import By
from pages.base_page import Page
from time import sleep
class CollapseSidebar(Page):
    # In the previous computer the settings button not working
    # MY_PROFILE_BUTTON = (By.XPATH, '//a[contains(@class,"account_block-2")]')
    # SETTING_BUTTON = (By.XPATH, "//a[.//span[contains(text(),'Settings')]]")
    SETTING_BUTTON = (By.CSS_SELECTOR, "a[href*= 'settings']")
    MENU_BUTTON = (By.CSS_SELECTOR, "a[href*= 'main-menu']")
    def click_on_settings(self):
        # this code is because another computer settings button can not navigate to settings page
        # print("=== currentURL ===", self.driver.current_url)
        # self.driver.get("https://soft.reelly.io")
        # print("if it has account_block:", "account_block-2" in self.driver.page_source)
        # self.wait_until_clickable_click(*self.MY_PROFILE_BUTTON)
        if self.is_mobile():
         self.wait_until_clickable_click(*self.MENU_BUTTON)
        browser = self.driver.capabilities.get('browserName', '').lower()
        if 'safari' in browser:
            sleep(3)
        # self.wait_until_appear(*self.SETTING_BUTTON)
        # self.wait_until_clickable_click(*self.SETTING_BUTTON)
        # Mobile
        element = self.driver.find_element(*self.SETTING_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)
