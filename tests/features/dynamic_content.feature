Feature: Dynamic content
  Test case steps 8 and 9: elements that appear, disappear or become enabled after a delay.

  Scenario: Hidden text is displayed after loading
    Given the Dynamic Loading page is open
    When I click the Start button
    Then the loading indicator appears and then disappears
    And the text "Hello World!" is displayed

  Scenario: Checkbox can be removed
    Given the Dynamic Controls page is open
    When I remove the checkbox
    Then the checkbox is not displayed
    And the message "It's gone!" is displayed in the checkbox section

  Scenario: Input field can be enabled and filled
    Given the Dynamic Controls page is open
    When I enable the input field
    And I type "Selenium" into the input field
    Then the input field is enabled
    And the message "It's enabled!" is displayed in the input section
    And the input field value is "Selenium"
