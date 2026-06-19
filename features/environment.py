from selenium import webdriver
from app.application import Application
from selenium.webdriver.chrome.options import Options

def browser_init(context,scenario_name):
    """
    :param context: Behave context
    """

    # context.driver = webdriver.Chrome()
    # HEADLESS MODE in Chrome####
    # options = webdriver.ChromeOptions()
    # options.add_argument('headless')
    # context.driver = webdriver.Chrome(
    #     options=options
    # )

    # HEADLESS MODE in Firefox####
    # options = webdriver.FirefoxOptions()
    # options.add_argument('-headless')
    # context.driver = webdriver.Firefox(
    #     options=options
    # )
    # context.driver.maximize_window()
    # context.driver.implicitly_wait(5)
    # context.app = Application(context.driver)

    ## BROWSERSTACK ###
    # Register for BrowserStack, then grab it from https://www.browserstack.com/accounts/settings
    # bs_user = 'sisizhou_TqliDE'
    # bs_key = 'CVU2HZxW3Yfa7BCy8ngs'
    # url = f'http://{bs_user}:{bs_key}@hub-cloud.browserstack.com/wd/hub'
    #
    # options = Options()
    # bstack_options = {
    #     "os" : "OS X",
    #     "osVersion" : "Tahoe",
    #     'browserName': 'Safari',
    #     'sessionName': scenario_name,
    # }
    # options.set_capability('bstack:options', bstack_options)
    # context.driver = webdriver.Remote(command_executor=url, options=options)
    # context.driver.implicitly_wait(4)
    # context.app = Application(context.driver)
    mobile_emulation = {"deviceName": "iPhone 12 Pro"}
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_experimental_option("mobileEmulation", mobile_emulation)
    context.driver = webdriver.Chrome(options=chrome_options)
    context.driver.implicitly_wait(4)
    context.app = Application(context.driver)

def before_scenario(context, scenario):
    print('\nStarted scenario: ', scenario.name)
    browser_init(context,scenario.name)


def before_step(context, step):
    print('\nStarted step: ', step)


def after_step(context, step):
    if step.status == 'failed':
        print('\nStep failed: ', step)


def after_scenario(context, feature):
    context.driver.quit()
