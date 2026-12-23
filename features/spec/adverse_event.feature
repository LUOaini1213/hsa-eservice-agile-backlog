@E6 @spec
Feature: Report a device adverse event online
  As a dealer or a device user
  I want to report an adverse event through the right online form
  So that HSA receives it on time with the information it needs

  Specification only. The review found that dealers email a Word form with a
  2 MB limit, and that the pages reviewed mention no immediate acknowledgement;
  HSA gives a reference number when it acknowledges the event later (B-01).
  HSA's public page gives 48 hours, 10 or 30 calendar days by category; the category names below
  follow the review's reading (B-04) and must be confirmed in refinement.

  @S-29
  Scenario: Submitting an initial report returns a reference number on screen
    Given I am a licensed dealer filling in the online initial report
    And every required field is complete
    When I submit the report
    Then I see a reference number and the date and time of receipt
    And I receive the same acknowledgement by email

  @S-29
  Scenario: Attachments are not limited by an email size cap
    Given I attach supporting files totalling 8 MB
    When I submit the report
    Then the report is accepted with all attachments

  @S-29
  Scenario: A missing required field is named before submission
    Given I leave the device's GMDN term empty
    When I submit the report
    Then the form is not submitted
    And the error names the GMDN term field and moves focus to it

  @S-30
  Scenario Outline: The deadline follows from the event category
    Given I am filling in the online initial report
    When I choose the event category "<category>"
    Then I see that the report is due within <deadline>

    Examples:
      | category                                                     | deadline          |
      | Serious public health threat                                 | 48 hours          |
      | Death or serious deterioration in state of health            | 10 calendar days  |
      | Possible death or serious injury if the event were to recur  | 30 calendar days  |

  @S-31
  Scenario: Finding an IMDRF code without leaving the form
    Given I am on the event coding section
    When I search for "battery"
    Then I see matching IMDRF device problem terms with their codes
    And choosing one fills in the code field

  @S-32
  Scenario: A clinic nurse reports without choosing a hospital
    Given I am a nurse at a GP clinic using the users' report form
    When I choose "Clinic or other setting" for where the event happened
    Then the hospital list is not required
    And I can submit the report

  @S-33
  Scenario: Consent accepts only one answer
    Given I am on the consent question
    When I choose "Yes"
    And I then choose "No"
    Then only "No" is selected

  @S-34
  Scenario Outline: The landing page sends each reporter to the right form
    Given I am on the adverse event reporting page
    When I say I am "<reporter>"
    Then I am taken to the "<form>"

    Examples:
      | reporter                                   | form                              |
      | a licensed dealer, manufacturer or importer | mandatory dealer report form      |
      | a healthcare professional or member of the public | voluntary user report form |
