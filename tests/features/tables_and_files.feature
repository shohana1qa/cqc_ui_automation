Feature: Tables, files and images
  Test case steps 18 to 20: reading and sorting a table, uploading a file and checking broken images.

  Scenario: A table row can be found by last name
    Given the Data Tables page is open
    When I find the row with last name "Conway" in the Example 1 table
    Then the "First Name" value of the row is "Tim"
    And the "Email" value of the row is "tconway@earthlink.net"
    And the "Due" value of the row is "$50.00"

  Scenario: The table can be sorted by last name
    Given the Data Tables page is open
    When I click the "Last Name" column header in the Example 1 table
    Then the last names in the Example 1 table are "Bach, Conway, Doe, Smith"

  Scenario: A file can be uploaded
    Given the File Upload page is open
    When I upload the file "test_upload.txt"
    Then the heading "File Uploaded!" is displayed
    And the uploaded file name is "test_upload.txt"

  Scenario: Broken images are detected
    Given the Broken Images page is open
    Then there are 3 images on the page
    And 2 of them are broken

  Scenario: A screenshot of the page is saved
    Given the Broken Images page is open
    When I take a screenshot named "broken_images"
    Then the screenshot file is saved
