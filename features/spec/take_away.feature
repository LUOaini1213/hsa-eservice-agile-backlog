@E4 @spec
Feature: Help me act on the answer
  Specification only: neither story is built in the prototype.

  @S-24
  Scenario: A saved link restores my answers
    Given I have answered every question
    When I choose "Save and continue later"
    And I open the saved link in a new browser session
    Then I see the same result as before
    And the link contains no company name, device name or other personal data

  @S-24
  Scenario: A saved link made under older rules says so
    Given I saved a link before the rules were updated
    When I open the saved link
    Then I see my answers re-assessed under the current rules
    And a notice says the rules changed since I saved

  @S-25
  Scenario: Starting a SHARE application from the result
    Given I am on the result page with an Importer's licence and the IBR Condition 1 route
    When I choose "Start these applications in SHARE"
    Then I am asked to log in with Corppass
    And the licence and registration applications open with my activity, class and approvals filled in
