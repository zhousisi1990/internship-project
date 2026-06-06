from pages.base_page import Page
from selenium.webdriver.common.by import By

class SignInPage(Page):
    USERNAME_FIELD = (By.ID, 'email-2')
    USERNAME = 'zhousisi1991@gmail.com'
    PASSWORD_FIELD = (By.ID, 'field')
    PASSWORD = '1234'
    SIGN_IN_BUTTON = (By.XPATH,"//a[text()='Continue']")
    EXPECTED_PARTIAL_URL ='https://find.reelly.io/'
    def sign_in(self):
      self.input_text(self.USERNAME,*self.USERNAME_FIELD)
      self.input_text(self.PASSWORD,*self.PASSWORD_FIELD)
      self.wait_until_clickable_click(*self.SIGN_IN_BUTTON)
      self.wait_until_url_contains(self.EXPECTED_PARTIAL_URL)



