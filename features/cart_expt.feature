@ui @cart_expt
Feature: Experiment cart features
  As a shopper
  I want to add products to my cart
  So that I can buy them later

  Background:
    Given I am on the login page
    And I login as "standard"
    And I should see the inventory page

  Scenario Outline: Experimentally add a product to the cart
    When I add product "<product_key>" to the cart
    Then the cart badge count should be "1"
    When I open the cart
    Then I should see product "<product_key>" in the cart

    Examples:
      | product_key         |
      | backpack            |
      | bike_light          |
      | custom_product_name |
