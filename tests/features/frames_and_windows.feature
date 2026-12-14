Feature: Frames and windows
  Test case steps 13 and 14: reading text from nested frames and working with a new tab.

  Scenario: Text of nested frames can be read
    Given the Nested Frames page is open
    Then the middle frame text is "MIDDLE"
    And the bottom frame text is "BOTTOM"

  Scenario: A link opens a new tab
    Given the Multiple Windows page is open
    When I click the Click Here link and switch to the new tab
    Then 2 tabs are open
    And the new tab heading is "New Window"

  Scenario: Closing the new tab returns to the original tab
    Given the Multiple Windows page is open
    And I click the Click Here link and switch to the new tab
    When I close the new tab and switch back to the original tab
    Then 1 tab is open
    And the original tab heading is "Opening a new window"
