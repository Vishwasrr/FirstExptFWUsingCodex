@ui @login
Feature: Login
  As a shopper
  I want to sign in to the store
  So that I can access the product catalog

  Scenario: Standard user can login
    Given I am on the login page
    When I login as "standard"
    Then I should see the inventory page
