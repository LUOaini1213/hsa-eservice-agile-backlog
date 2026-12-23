@E2
Feature: Show my answer on one page
  As a regulatory executive
  I want licences, route, fees, documents and access steps in one result
  So that I do not assemble them from 13 pages

  Expected figures were transcribed from HSA's public fees page as read on
  2026-10-15 (the prototype's as-at date): licence $1,110 each, application
  $560, Class B immediate evaluation $1,000.

  Background:
    Given the checker is open

  @S-03 @S-11 @S-14 @S-15 @S-17 @executable
  Scenario: Class B importer and wholesaler with one FDA clearance (persona P1)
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
    Then I see the result page after 8 questions
    And the dealer's licences are:
      | licence              | fee    |
      | Importer's licence   | $1,110 |
      | Wholesaler's licence | $1,110 |
    And the recommended route is "Immediate Class B Registration (IBR), Condition 1"
    And the route fees read "HSA fees: $560 application + $1,000 evaluation"
    And the indicative first-year fees are "$3,780"
    And the document checklist has 14 items
    And the access steps mention "Corppass administrator"

  @S-12 @executable
  Scenario: Class C approvals granted via the EU-Australia MRA (persona P2)
    When I answer these questions in order:
      | question                          | answer                                                                                             |
      | do with the device                | Bring it into Singapore (import); Sell or supply it to other businesses, or export it (wholesale)  |
      | registered with ACRA              | Yes                                                                                                |
      | risk class                        | Class C                                                                                            |
      | describe the device               | None of these                                                                                      |
      | reference agencies                | Australia TGA (Device Registration Licence); EU Notified Body (qualifying EC/MDR/IVDR certificate) |
      | Mutual Recognition Agreement      | Yes, or I'm not sure                                                                               |
      | marketed for at least three years | No, or I'm not sure                                                                                |
      | linked anywhere in the world      | No                                                                                                 |
      | ever rejected                     | No                                                                                                 |
    Then I see the result page after 9 questions
    And the recommended route is "Abridged route"
    And the indicative first-year fees are "$6,680"

  @S-11 @executable
  Scenario Outline: For Class B, EU and TGA approvals count as one
    When I answer these questions in order:
      | question                          | answer                           |
      | do with the device                | Bring it into Singapore (import) |
      | registered with ACRA              | Yes                              |
      | risk class                        | Class B                          |
      | describe the device               | None of these                    |
      | reference agencies                | <approvals>                      |
      | marketed for at least three years | No, or I'm not sure              |
      | linked anywhere in the world      | No                               |
      | ever rejected                     | No                               |
    Then I see the result page after 8 questions
    And the recommended route is "<route>"

    Examples:
      | approvals                                                                                          | route                                             |
      | Australia TGA (Device Registration Licence); EU Notified Body (qualifying EC/MDR/IVDR certificate) | Abridged route                                    |
      | Health Canada; US FDA (510(k), De Novo or PMA)                                                     | Immediate Class B Registration (IBR), Condition 2 |

  @S-11 @executable
  Scenario Outline: One failed condition rules out every Class B immediate route
    When I answer these questions in order:
      | question                          | answer                           |
      | do with the device                | Bring it into Singapore (import) |
      | registered with ACRA              | Yes                              |
      | risk class                        | Class B                          |
      | describe the device               | <device>                         |
      | reference agencies                | <agencies>                       |
      | marketed for at least three years | Yes                              |
      | linked anywhere in the world      | <safety issue>                   |
      | ever rejected                     | <rejected>                       |
    Then the recommended route is "Abridged route"
    And the route fees read "HSA fees: $560 application + $2,010 evaluation"

    Examples:
      | device                                               | agencies                                       | safety issue         | rejected             |
      | None of these                                        | US FDA (510(k), De Novo or PMA)                | Yes, or I'm not sure | No                   |
      | None of these                                        | US FDA (510(k), De Novo or PMA)                | No                   | Yes, or I'm not sure |
      | It is solely a standalone medical mobile application | Health Canada; US FDA (510(k), De Novo or PMA) | Yes, or I'm not sure | No                   |
      | It is solely a standalone medical mobile application | Health Canada; US FDA (510(k), De Novo or PMA) | No                   | Yes, or I'm not sure |

  @S-12 @executable
  Scenario Outline: A failed condition closes the faster Class C routes it applies to
    When I answer these questions in order:
      | question                          | answer                                         |
      | do with the device                | Bring it into Singapore (import)               |
      | registered with ACRA              | Yes                                            |
      | risk class                        | Class C                                        |
      | describe the device               | <device>                                       |
      | reference agencies                | Health Canada; US FDA (510(k), De Novo or PMA) |
      | marketed for at least three years | Yes                                            |
      | linked anywhere in the world      | <safety issue>                                 |
      | ever rejected                     | <rejected>                                     |
    Then the recommended route is "<route>"

    Examples:
      | device                                               | safety issue         | rejected             | route                                  |
      | It is solely a standalone medical mobile application | Yes, or I'm not sure | No                   | Expedited Class C Registration (ECR-2) |
      | It is solely a standalone medical mobile application | No                   | Yes, or I'm not sure | Abridged route                         |
      | Hip, knee or shoulder joint replacement implant      | No                   | No                   | Abridged route                         |

  @S-13 @executable
  Scenario: Class D device with no reference approvals goes to the full route
    When I answer these questions in order:
      | question             | answer                           |
      | do with the device   | Bring it into Singapore (import) |
      | registered with ACRA | Yes                              |
      | risk class           | Class D (highest risk)           |
      | describe the device  | None of these                    |
      | reference agencies   | None of these                    |
    Then I see the result page after 5 questions
    And the recommended route is "Full route (Priority Review Scheme can be opted into)"
    And the indicative first-year fees are "$13,670"

  @S-13 @executable
  Scenario Outline: An excluded category or a past rejection rules out the Class D expedited route
    When I answer these questions in order:
      | question             | answer                                         |
      | do with the device   | Bring it into Singapore (import)               |
      | registered with ACRA | Yes                                            |
      | risk class           | Class D (highest risk)                         |
      | describe the device  | <category>                                     |
      | reference agencies   | Health Canada; US FDA (510(k), De Novo or PMA) |
      | ever rejected        | <rejected>                                     |
    Then the recommended route is "<route>"
    And the indicative first-year fees are "<total>"

    Examples:
      | category                                                                                        | rejected             | route                                | total  |
      | None of these                                                                                   | No                   | Expedited Class D Registration (EDR) | $7,600 |
      | Active implantable device, or implant in contact with the central circulatory or nervous system | No                   | Abridged route                       | $7,920 |
      | None of these                                                                                   | Yes, or I'm not sure | Abridged route                       | $7,920 |

  @S-13 @executable
  Scenario: A Class D device containing a drug uses the drug-device fees
    When I answer these questions in order:
      | question             | answer                                            |
      | do with the device   | Bring it into Singapore (import)                  |
      | registered with ACRA | Yes                                               |
      | risk class           | Class D (highest risk)                            |
      | describe the device  | It contains a registrable drug in a secondary role |
      | reference agencies   | None of these                                     |
    Then I see the result page after 5 questions
    And the route fees read "HSA fees: $560 application + $75,600 evaluation"

  @S-03 @executable
  Scenario: A manufacturer without a UEN needs one licence and ACRA registration first
    When I answer these questions in order:
      | question             | answer                                |
      | do with the device   | Make, assemble, package or label it   |
      | registered with ACRA | No, not yet                           |
      | risk class           | Class A (low risk)                    |
    Then the dealer's licences are:
      | licence                | fee    |
      | Manufacturer's licence | $1,110 |
    And "Do this first" says "Register a business entity with ACRA first"

  @S-21 @executable
  Scenario: A retailer needs no dealer's licence and no registration
    When I answer these questions in order:
      | question             | answer                                                 |
      | do with the device   | Sell it only to end users, such as patients or clinics |
      | registered with ACRA | Yes                                                    |
      | risk class           | Class B                                                |
    Then I see the result page after 3 questions
    And no dealer's licence is listed
    And I see a warning containing "A wholesaler's licence is not required for supply to end users"
    And the indicative first-year fees are "$0"

  @S-21 @executable
  Scenario: Import solely for re-export uses the Special Access Route
    When I answer these questions in order:
      | question             | answer                                                   |
      | do with the device   | Import it only to re-export it, not for use in Singapore |
      | registered with ACRA | Yes                                                      |
      | risk class           | Class B                                                  |
    Then I see the result page after 3 questions
    And the registration section says "Apply under the Special Access Route for import for re-export"
    And the indicative first-year fees are "$2,500"

  @S-21 @executable
  Scenario: A company that sells to end users and also re-exports gets both answers
    When I answer these questions in order:
      | question             | answer                                                                                                           |
      | do with the device   | Sell it only to end users, such as patients or clinics; Import it only to re-export it, not for use in Singapore |
      | registered with ACRA | Yes                                                                                                              |
      | risk class           | Class B                                                                                                          |
    Then I see the result page after 3 questions
    And the registration section says "Units you import only to re-export: product registration is not mandatory"
    And the registration section says "Units you sell to end users: no registration application from you"
    And I see a warning containing "This result assumes these are different units"
    And the indicative first-year fees are "$2,500"

  @S-16 @executable
  Scenario: Quality system evidence is a choice of one, with a Class A declaration
    When I answer these questions in order:
      | question             | answer                           |
      | do with the device   | Bring it into Singapore (import) |
      | registered with ACRA | Yes                              |
      | risk class           | Class A (low risk)               |
    Then the licence section says "upload one of these"
    And the licence section says "Declaration of Conformity to ISO 13485 or GDPMDS (Class A only)"
