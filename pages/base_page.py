from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open_url(self,end_url=''):
        self.driver.get(f' https://soft.reelly.io/{end_url}')

    def find_element(self,*locator):
        return self.driver.find_element(*locator)

    def find_elements(self,*locator):
        return self.driver.find_elements(*locator)

    def click(self, *locator):
        return self.driver.find_element(*locator).click()

    def input_text(self,text,*locator):
        return self.driver.find_element(*locator).send_keys(text)

    def input_text_firefox(self,text,*locator):
        input_field = self.wait_until_appear(*locator)
        ActionChains(self.driver) \
            .double_click(input_field) \
            .click(input_field) \
            .send_keys(text) \
            .perform()
        self.wait.until(lambda d: input_field.get_attribute('value') == text)

    def wait_until_clickable(self, *locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator),
            message=f'Element by {locator} not clickable'
        )
        return element

    def wait_until_clickable_click(self, *locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator),
            message=f'Element by {locator} not clickable'
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        self.driver.execute_script("arguments[0].click();", element)

    def wait_until_appear(self, *locator):
        element = self.wait.until(
            EC.visibility_of_element_located(locator),
            message=f'Element by {locator} not visible'
        )
        return element

    def hover(self,*locator):
        element = self.driver.find_element(*locator)
        ActionChains(self.driver).move_to_element(element).perform()

    def verify_text(self, expected_result, *locator):
        actual_result = self.find_element(*locator).text
        assert expected_result == actual_result, \
            f'Expected "{expected_result}", but got"{actual_result}"'

    def wait_until_url_contains(self, expected_partial_url):
        self.wait.until(
            EC.url_contains(expected_partial_url),
            message=f'Expected "{expected_partial_url}" not in "{self.driver.current_url}"'
        )

    def is_mobile(self):
        ua = self.driver.execute_script("return navigator.userAgent")
        print(f"\nUser Agent: {ua}")  # 调试用，确认后可删
        return "Mobile" in ua