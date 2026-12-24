@E3 @E4
Feature: Let me trust the answer and act on it
  As a regulatory executive
  I want to see sources, conflicts between HSA pages and irreversible consequences
  So that I do not pick a route HSA later rejects

  Background:
    Given the checker is open

  @S-02 @executable
  Scenario: The tool says what it is and when its rules were read
    Then the notice says "Independent concept prototype, not an HSA service."
    And the notice shows the as-at date "2026-10-15"

  @S-18 @executable
  Scenario: Conflicting HSA pages are flagged for the Class C expedited route ECR-2
    When I answer these questions in order:
      | question                          | answer                                         |
      | do with the device                | Bring it into Singapore (import)               |
      | registered with ACRA              | Yes                                            |
      | risk class                        | Class C                                        |
      | describe the device               | None of these                                  |
      | reference agencies                | Health Canada; US FDA (510(k), De Novo or PMA) |
      | marketed for at least three years | No, or I'm not sure                            |
      | linked anywhere in the world      | No                                             |
      | ever rejected                     | No                                             |
    Then the recommended route is "Expedited Class C Registration (ECR-2)"
    And the route fees read "HSA fees: $560 application + $3,340 evaluation"
    And I see a warning containing "'no prior rejection/withdrawal' for ECR-2"
    And I see a warning containing "This tool applies the stricter reading"

  @S-18 @S-19 @executable
  Scenario: P1's immediate route carries the forfeiture warning but no conflict warning
    When I answer these questions in order:
      | question                          | answer                                                                                            |
      | do with the device                | Bring it into Singapore (import); Sell or supply it to other businesses, or export it (wholesale) |
      | registered with ACRA              | Yes                                                                                               |
      | risk class                        | Class B                                                                                           |
      | describe the device               | None of these                                                                                     |
      | reference agencies                | US FDA (510(k), De Novo or PMA)                                                                   |
      | marketed for at least three years | Yes                                                                                               |
      | linked anywhere in the world      | No                                                                                                |
      | ever rejected                     | No                                                                                                |
    Then I see a warning containing "an error in eligibility forfeits the registration"
    And I do not see a warning containing "HSA pages differ"

  @S-18 @executable
  Scenario: IBR Condition 2 carries no conflict warning, as its guide states the past-rejection condition
    When I answer these questions in order:
      | question                          | answer                                         |
      | do with the device                | Bring it into Singapore (import)               |
      | registered with ACRA              | Yes                                            |
      | risk class                        | Class B                                        |
      | describe the device               | None of these                                  |
      | reference agencies                | Health Canada; US FDA (510(k), De Novo or PMA) |
      | marketed for at least three years | No, or I'm not sure                            |
      | linked anywhere in the world      | No                                             |
      | ever rejected                     | No                                             |
    Then the recommended route is "Immediate Class B Registration (IBR), Condition 2"
    And I do not see a warning containing "HSA pages differ"

  @S-19 @executable
  Scenario: No forfeiture warning when no immediate route is recommended
    When I answer these questions in order:
      | question             | answer                           |
      | do with the device   | Bring it into Singapore (import) |
      | registered with ACRA | Yes                              |
      | risk class           | Class D (highest risk)           |
      | describe the device  | None of these                    |
      | reference agencies   | None of these                    |
    Then I do not see a warning containing "forfeits"

  @S-20 @executable
  Scenario: Every source link opens the HSA page in a new tab
    When I answer these questions in order:
      | question             | answer                           |
      | do with the device   | Bring it into Singapore (import) |
      | registered with ACRA | Yes                              |
      | risk class           | Class A (low risk)               |
    Then the result has at least 5 source links
    And every source link points to an HSA or gov.sg address and opens in a new tab

  @S-22 @executable
  Scenario: The answer can be printed or saved as PDF
    When I answer these questions in order:
      | question             | answer                           |
      | do with the device   | Bring it into Singapore (import) |
      | registered with ACRA | Yes                              |
      | risk class           | Class A (low risk)               |
    And I press "Print or save as PDF"
    Then the browser print dialog is requested

  @S-23 @executable
  Scenario: The answer can be copied as text for a colleague
    When I answer these questions in order:
      | question             | answer                           |
      | do with the device   | Bring it into Singapore (import) |
      | registered with ACRA | Yes                              |
      | risk class           | Class A (low risk)               |
    And I press "Copy as text"
    Then the copied text contains "Licences you need:"
    And the copied text contains "Importer's licence: $1,110 a year"

  @S-09 @executable
  Scenario: Changing answers from the result starts again at the first question
    When I answer these questions in order:
      | question             | answer                           |
      | do with the device   | Bring it into Singapore (import) |
      | registered with ACRA | Yes                              |
      | risk class           | Class A (low risk)               |
    And I press "Change answers"
    Then I am still on the question containing "do with the device"
    And "Bring it into Singapore (import)" is ticked
