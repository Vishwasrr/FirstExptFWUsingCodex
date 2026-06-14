@ui @social_media
Feature: Check if social media icons are clickable
  As a shopper
  I want to add products to my cart
  Explore their social media pages
  So that I can follow them on social media

  Background:
    Given I am on the login page
    And I login as "standard"
    And I should see the inventory page

  Scenario Outline: Add a product to the cart
    When I add product custom product "<product_key>" to the cart
    When I open the cart
    Then I ensure the "<social_media_key>" is clickable
#    parametrize the social media icons later
#    Then I return to the cart page
#    Then I make sure the Twitter icon is clickable
#    Then I make sure the Facebook icon is clickable

    Examples:
      | product_key         | social_media_key |
      | custom_product_name | linkedin_icon    |
