from behave import given, when, then

@when("Log in to the page")
def sign_in(context):
    context.app.sign_in_page.sign_in()
