Feature: JavaScript alerts
  Test case steps 10 to 12: alert, confirm and prompt dialogs.

  Background:
    Given the JavaScript Alerts page is open

  Scenario: JS Alert is accepted
    When I click "Click for JS Alert" and accept the dialog
    Then the dialog text is "I am a JS Alert"
    And the result is "You successfully clicked an alert"

  Scenario: JS Confirm is cancelled
    When I click "Click for JS Confirm" and cancel the dialog
    Then the dialog text is "I am a JS Confirm"
    And the result is "You clicked: Cancel"

  Scenario: Text is entered in JS Prompt
    When I click "Click for JS Prompt", enter "Selenium" and confirm
    Then the result is "You entered: Selenium"
