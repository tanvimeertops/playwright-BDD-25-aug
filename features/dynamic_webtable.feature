Feature: Validate dynamic table CPU value

Scenario: Compare Chrome CPU value with label
    Given I navigate to the dynamic table page
    When I fetch CPU value for Chrome from the table
    And I fetch CPU value from the label
    Then both values should match