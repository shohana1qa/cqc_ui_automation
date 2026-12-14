Feature: Mouse and keyboard actions
  Test case steps 15 to 17: hover, drag and drop and key presses.

  Scenario: Caption appears when hovering over an avatar
    Given the Hovers page is open
    And the caption of avatar 1 is not displayed
    When I hover over avatar 1
    Then the caption of avatar 1 is "name: user1"
    And the View profile link of avatar 1 is displayed

  Scenario: Blocks swap places after drag and drop
    Given the Drag and Drop page is open
    When I drag block "A" onto block "B"
    Then block 1 is "B"
    And block 2 is "A"

  Scenario: Pressed ESCAPE key is shown in the result
    Given the Key Presses page is open
    When I focus the input field and press ESCAPE
    Then the key press result is "You entered: ESCAPE"

  Scenario: Pressed TAB key is shown in the result
    Given the Key Presses page is open
    When I focus the input field and press TAB
    Then the key press result is "You entered: TAB"
