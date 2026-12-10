Feature: Main page and form authentication
  Test case steps 1 to 4: the main page is loaded,
  a user can not log in with a wrong password, can log in with valid credentials and can log out.

  Background:
    Given the main page is open

  Scenario: Main page is loaded
    Then the page title is "The Internet"
    And the main heading contains "Welcome to the-internet"
    And the list of example links is not empty

  Scenario: Login fails with an invalid password
    When I follow the "Form Authentication" link
    And I log in with username "tomsmith" and password "wrong123"
    Then the current URL ends with "/login"
    And a red message containing "Your password is invalid!" is displayed

  Scenario: Login succeeds with valid credentials after a failed attempt
    Given I follow the "Form Authentication" link
    And I log in with username "tomsmith" and password "wrong123"
    When I log in with valid credentials
    Then the current URL ends with "/secure"
    And a green message "You logged into a secure area!" is displayed
    And the Logout button is visible

  Scenario: Logout returns the user to the login page
    Given I follow the "Form Authentication" link
    And I log in with valid credentials
    When I click the Logout button
    Then the current URL ends with "/login"
    And the message "You logged out of the secure area!" is displayed on the login page
