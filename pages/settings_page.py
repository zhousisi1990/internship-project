from selenium.webdriver.common.by import By
from pages.base_page import Page
from time import sleep

class SettingsPage(Page):
     EN_LANGUAGE_BUTTON = (By.ID, "w-dropdown-toggle-0")
     RU_LANGUAGE_BUTTON = (By.XPATH, "//a[text()='RU']")
     EXPECTED_LANGUAGE = "RU"
     def change_language(self):
         if self.is_mobile():
             self.wait_until_clickable_click(*self.EN_LANGUAGE_BUTTON)
         else:
             self.hover(*self.EN_LANGUAGE_BUTTON)
         self.wait_until_clickable_click(*self.RU_LANGUAGE_BUTTON)
     def verify_language_changed(self):
         self.verify_text(self.EXPECTED_LANGUAGE,*self.EN_LANGUAGE_BUTTON)

