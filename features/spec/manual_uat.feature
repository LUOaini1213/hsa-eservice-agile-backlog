@E1 @E2 @spec @manual
Feature: Checks that need a person
  These scenarios cover stories that are built in the prototype but whose
  acceptance needs human judgement or assistive technology. They are run by
  hand in UAT (uat/uat-plan.md) and are not automated.

  @S-10
  Scenario: A screen reader announces each new question and the error
    Given I use NVDA with Chrome on Windows
    When I move from one question to the next
    Then NVDA reads the question heading and its help text
    When I continue without choosing an option
    Then NVDA reads the error message once

  @S-15
  Scenario: A regulatory specialist confirms the document checklist matches the route guide
    Given the result shows the document checklist for "Immediate Class B Registration (IBR), Condition 1"
    When a reviewer compares it with HSA's Class B immediate route guide
    Then every document in the guide appears in the checklist
    And no document appears that the guide does not ask for

  @S-14
  Scenario: A finance colleague can reproduce the total from HSA's fees page
    Given the result shows an indicative first-year total of "$3,780" for persona P1
    When a colleague adds the licence, application and evaluation fees from HSA's fees page
    Then they reach the same total

  @S-03
  Scenario: Test participants understand the activity options
    Given five participants who match persona P1
    When each chooses activities for their own company
    Then at least four choose the activities that match their licence needs without asking for help
