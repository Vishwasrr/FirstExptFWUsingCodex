import sys
import logging

from behave import then, when

from src.pages.cart_page import CartPage
from src.pages.inventory_page import InventoryPage

logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(message)s")


@when('I add product "{product_key}" to the cart')
def step_add_product_to_cart(context, product_key):
    product = context.test_data.get("products", product_key)
    InventoryPage(context).add_product_to_cart(product["name"])


@when(u'I add product custom product "{custom_product_name}" to the cart')
def step_add_custom_product_to_the_cart(context, custom_product_name):
    product = context.test_data.get("products", custom_product_name)
    InventoryPage(context).add_product_to_cart(product["name"])


@then('the cart badge count should be "{expected_count}"')
def step_verify_cart_count(context, expected_count):
    actual_count = InventoryPage(context).cart_count()
    assert actual_count == expected_count, f"Expected cart count {expected_count}, got {actual_count}."


@when("I open the cart")
def step_open_cart(context):
    InventoryPage(context).open_cart()


@then('I should see product "{product_key}" in the cart')
def step_verify_product_in_cart(context, product_key):
    product = context.test_data.get("products", product_key)
    # how it works: products['backpack'] = "Sauce Labs Backpack" because product_key="backpack"
    logging.info(f"Product contents {product}", product)
    assert CartPage(context).has_product(product["name"]), f"{product['name']} was not found in the cart."


@then('I ensure the "{social_media_key}" is clickable')
def step_ensure_if_social_media_icons_are_clickable(context, social_media_key):
    icon = context.test_data.get("social_media_icon", social_media_key)
    logging.info(icon)
    assert CartPage(context).is_social_icon_clickable(icon["name"]), f"{icon['name']} icon is not clickable."


