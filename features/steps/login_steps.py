import logging

from behave import given, then, when

from src.pages.login_page import LoginPage
from src.pages.inventory_page import InventoryPage


logger = logging.getLogger("steps.login")


@given('I am on the login page')
def step_open_login_page(context):
    logger.info("Step: open login page")
    LoginPage(context).open()


@when('I login as "{user_key}"')
@given('I login as "{user_key}"')
def step_login(context, user_key):
    logger.info("Step: login | user_key=%s", user_key)
    user = context.test_data.get("users", user_key)
    LoginPage(context).login(user["username"], user["password"])


@then("I should see the inventory page")
@given("I should see the inventory page")
def step_verify_inventory_page(context):
    logger.info("Step: verify inventory page is displayed")
    assert InventoryPage(context).is_loaded(), (
        "Inventory page was not displayed.\n"
        "  Start debugging: Check whether login succeeded, then inventory_page.title in config/locators.yaml."
    )
