Feature: Basic form elements
  Test case steps 5 to 7: checkboxes, dropdown list and adding or removing elements.

  Scenario: Clicking the checkboxes inverts their states
    Given the Checkboxes page is open
    And checkbox 1 is unchecked
    And checkbox 2 is checked
    When I click each checkbox
    Then checkbox 1 is checked
    And checkbox 2 is unchecked

  Scenario: An option can be selected in the dropdown
    Given the Dropdown page is open
    When I select "Option 2" in the dropdown
    Then the selected option is "Option 2" with value "2"
    And the dropdown option "Please select an option" is disabled

  Scenario: Elements can be added
    Given the Add/Remove Elements page is open
    When I add 5 elements
    Then 5 Delete buttons are displayed

  Scenario: Added elements can be deleted
    Given the Add/Remove Elements page is open
    And I add 5 elements
    When I delete 2 elements
    Then 3 Delete buttons are displayed
