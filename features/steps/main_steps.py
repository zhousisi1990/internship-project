from behave import given, when, then

@given('Open the main page')
def open_main_page(context):
         context.app.page.open_url()
