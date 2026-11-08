@E1
Feature: Tell me what applies
  As a regulatory executive (persona P1)
  I want to answer factual questions about my company and device
  So that the checker, not I, interprets HSA's licence and route rules

  These scenarios run against the prototype in prototype/ (a pinned copy of the
  review's redesign). Question rows match on part of the question heading, so a
  question shown out of order or not at all fails the scenario.

  Background:
    Given the checker is open

  @S-05 @executable
  Scenario: A Class A importer answers only three questions
    When I answer these questions in order:
      | question             | answer                           |
      | do with the device   | Bring it into Singapore (import) |
      | registered with ACRA | Yes                              |
      | risk class           | Class A (low risk)               |
    Then I see the result page after 3 questions
    And the registration section says "Class A devices are exempt from product registration"

  @S-06 @executable
  Scenario Outline: The progress counter never overstates the number of questions
    When I answer these questions in order:
      | question           | answer     |
      | do with the device | <activity> |
    Then the counter reads "<counter>"

    Examples:
      | activity                                               | counter               |
      | Bring it into Singapore (import)                       | Question 2 of up to 9 |
      | Sell it only to end users, such as patients or clinics | Question 2 of 3       |

  @S-06 @executable
  Scenario: The first question shows an upper bound, not a fixed total
    Then the counter reads "Question 1 of up to 9"

  @S-07 @executable
  Scenario: Continuing without an answer explains what to fix
    When I continue without choosing an option
    Then I see the error "Choose at least one option."
    And the error is announced to assistive technology
    And I am still on the question containing "do with the device"

  @S-07 @executable
  Scenario: A single-choice question asks for one option
    When I answer these questions in order:
      | question           | answer                           |
      | do with the device | Bring it into Singapore (import) |
    And I continue without choosing an option
    Then I see the error "Choose an option."

  @S-08 @executable
  Scenario: "None of these" and an agency cannot both be ticked
    When I answer these questions in order:
      | question             | answer                           |
      | do with the device   | Bring it into Singapore (import) |
      | registered with ACRA | Yes                              |
      | risk class           | Class B                          |
      | describe the device  | None of these                    |
    And I tick "US FDA (510(k), De Novo or PMA)"
    And I tick "Health Canada"
    And I tick "None of these"
    Then "None of these" is ticked
    And "US FDA (510(k), De Novo or PMA)" is not ticked
    And "Health Canada" is not ticked
    When I tick "Health Canada"
    Then "None of these" is not ticked

  @S-09 @executable
  Scenario: Going back keeps my earlier answer
    When I answer these questions in order:
      | question             | answer                           |
      | do with the device   | Bring it into Singapore (import) |
      | registered with ACRA | No, not yet                      |
    And I go back
    Then I am still on the question containing "registered with ACRA"
    And "No, not yet" is ticked

  @S-04 @executable
  Scenario: Not knowing the risk class blocks the route and points to HSA's tools
    When I answer these questions in order:
      | question             | answer                                                   |
      | do with the device   | Bring it into Singapore (import)                         |
      | registered with ACRA | Yes                                                      |
      | risk class           | I don't know yet, or I'm not sure it is a medical device |
    Then I see the result page after 3 questions
    And "Do this first" says "find its risk class with HSA's self-help tools"
    And the result links to "Is it a medical device? (HSA tool)"
    And the result links to "Risk classification tool (HSA)"

  @S-10 @executable
  Scenario: Completing the checker with the keyboard only
    Then keyboard focus is on the question heading
    When I answer these questions using only the keyboard:
      | question             | answer                           |
      | do with the device   | Bring it into Singapore (import) |
      | registered with ACRA | Yes                              |
      | risk class           | Class A (low risk)               |
    Then I see the result page after 3 questions
    And keyboard focus is on the result heading
