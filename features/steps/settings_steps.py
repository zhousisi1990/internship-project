from behave import given, when, then

@when("Change the language of the page to Russian. The option will be “RU” which is the list of the languages")
def change_language(context):
    context.app.settings_page.change_language()

@then("Verify the language has changed")
def verify_language_changed(context):
    context.app.settings_page.verify_language_changed()