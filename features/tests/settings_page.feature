Feature: Test cases for settings page

  Scenario: User can change the language from the page
    Given Open the main page
    When Log in to the page
    And Click on the setting option
    And Change the language of the page to Russian. The option will be “RU” which is the list of the languages
    Then Verify the language has changed