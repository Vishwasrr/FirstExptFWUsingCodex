import logging

from behave import then, when

from src.pages.cart_page import CartPage
from src.pages.inventory_page import InventoryPage

logger = logging.getLogger("steps.cart")


@when('I add product "{product_key}" to the cart')
def step_add_product_to_cart(context, product_key):
    logger.info("Step: add product to cart | product_key=%s", product_key)
    product = context.test_data.get("products", product_key)
    InventoryPage(context).add_product_to_cart(product["name"])


@when(u'I add product custom product "{custom_product_name}" to the cart')
def step_add_custom_product_to_the_cart(context, custom_product_name):
    logger.info("Step: add custom product to cart | product_key=%s", custom_product_name)
    product = context.test_data.get("products", custom_product_name)
    InventoryPage(context).add_product_to_cart(product["name"])


@then('the cart badge count should be "{expected_count}"')
def step_verify_cart_count(context, expected_count):
    logger.info("Step: verify cart badge count | expected_count=%s", expected_count)
    actual_count = InventoryPage(context).cart_count()
    assert actual_count == expected_count, (
        "Cart badge count mismatch.\n"
        f"  Expected: {expected_count}\n"
        f"  Actual: {actual_count}\n"
        "  Start debugging: Check InventoryPage.cart_count() and locator inventory_page.cart_badge in config/locators.yaml."
    )


@when("I open the cart")
def step_open_cart(context):
    logger.info("Step: open cart")
    InventoryPage(context).open_cart()


@then('I should see product "{product_key}" in the cart')
def step_verify_product_in_cart(context, product_key):
    logger.info("Step: verify product in cart | product_key=%s", product_key)
    product = context.test_data.get("products", product_key)
    logger.info("Resolved product data: %s", product)
    assert CartPage(context).has_product(product["name"]), (
        "Expected product was not found in the cart.\n"
        f"  Product key: {product_key}\n"
        f"  Product name: {product['name']}\n"
        "  Start debugging: Check config/test_data.yaml products, then cart_page.item_by_name in config/locators.yaml."
    )


@then('I ensure the "{social_media_key}" is clickable')
def step_ensure_if_social_media_icons_are_clickable(context, social_media_key):
    logger.info("Step: verify social media icon clickable | social_media_key=%s", social_media_key)
    icon = context.test_data.get("social_media_icon", social_media_key)
    logger.info("Resolved social media data: %s", icon)
    assert CartPage(context).is_social_icon_clickable(icon["name"]), (
        "Social media icon is not clickable.\n"
        f"  Social media key: {social_media_key}\n"
        f"  Expected link text: {icon['name']}\n"
        "  Start debugging: Check config/test_data.yaml social_media_icon values, then cart_page.social_media_icon_by_name in config/locators.yaml."
    )
