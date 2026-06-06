from behave import given, when, then

@when("Click on the setting option")
def click_on_settings(context):
    context.app.my_profile_page.click_on_settings()