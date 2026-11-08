@E5 @spec
Feature: Reach the checker and keep its rules right
  Specification only. These stories change HSA's own pages and processes, which
  this project cannot run or test. They are written so that a delivery team
  could automate them against a test environment.

  @S-01
  Scenario: The "Check device's route" button opens the checker
    Given I am on the Registration overview page
    When I select "Check device's route"
    Then the market-entry checker opens on an hsa.gov.sg address
    And I am not taken to a search engine

  @S-01
  Scenario Outline: Old checker addresses redirect instead of returning 404
    When I request "<old address>"
    Then the response redirects to the market-entry checker
    And the response status is not 404

    Examples:
      | old address                                            |
      | the requirements checker link on the tools page        |
      | the requirements checker link on a self-help result    |

  @S-27
  Scenario: A broken link raises an alert within one day
    Given the scheduled link check runs daily over the guidance pages and self-help tools
    And a link on a guidance page returns HTTP 404
    When the next scheduled check completes
    Then the content owner receives an alert naming the page, the link text and the status
    And the alert is repeated each day until the link works

  @S-27
  Scenario: Redirects that end on a working page are not reported
    Given a link redirects once and ends on a page returning HTTP 200
    When the scheduled link check completes
    Then no alert is raised for that link

  @S-26
  Scenario: One edit to a route condition updates every page that shows it
    Given the condition "no prior rejection or withdrawal" is held once in the rules table for IBR Condition 2
    When the content owner removes it from the table and publishes
    Then the Registration overview, the Class B immediate guide and the checker all stop listing it

  @S-26
  Scenario: A page cannot publish a condition that is not in the table
    Given a route guide is edited by hand to add a condition
    When the page is published
    Then publishing is blocked with a message to edit the rules table instead

  @S-28
  Scenario: A rule change that alters a persona's route is held for review
    Given the acceptance scenarios for the checker pass on the current rules
    When the content owner changes the Class B immediate evaluation fee
    Then the acceptance run fails on the scenarios that state that fee
    And the change is not published until a reviewer approves the updated scenarios
