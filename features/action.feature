Feature: Actions
Scenario: Hover over user profile
    Given I navigate to the hover page
    When I hover over user 1
    Then I should see the user name
Scenario: Right click on context menu
    Given I navigate to the context menu page
    When I right click on the box
    Then I should see the context menu alert