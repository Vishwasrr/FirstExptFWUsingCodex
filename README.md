# Python Selenium BDD Framework

This is a Python Selenium BDD framework using `behave`, which is Python's common Cucumber-style runner. It keeps test code small by moving reusable behavior into page objects, test data into YAML, locators into YAML, and setup/teardown into Behave hooks.

## Project Structure

```text
.
|-- config/
|   |-- config.yaml          # environment, browser, timeout, report settings
|   |-- locators.yaml        # XPaths/CSS/IDs in one reusable locator store
|   `-- test_data.yaml       # users, products, and other reusable test data
|-- features/
|   |-- login.feature        # BDD scenario for login
|   |-- cart.feature         # BDD scenario for add to cart
|   |-- environment.py       # thin Behave hook adapter; Behave auto-loads this file
|   `-- steps/               # step definitions mapped to feature files
|-- src/
|   |-- core/                # config, driver factory, hooks, locators, test data
|   |-- pages/               # page objects and Selenium interactions
|   `-- utils/               # screenshots, report generation, email utility
|-- scripts/
|   `-- run_tests.ps1        # local test runner
|-- .gitlab-ci.yml           # GitLab CI starter pipeline
|-- behave.ini               # Behave runner configuration
|-- requirements.txt         # Python dependencies
`-- .env.example             # local override template
```

## Step-by-Step Setup

1. Create a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Create local environment overrides:

```powershell
Copy-Item .env.example .env
```

4. Run all tests:

```powershell
.\scripts\run_tests.ps1
```

5. Run only login tests:

```powershell
.\scripts\run_tests.ps1 -Tags "@login"
```

6. Run headless:

```powershell
.\scripts\run_tests.ps1 -Headless "true"
```

## Where To Add New Things

Add feature scenarios in `features/*.feature`.

Add or reuse step definitions in `features/steps/*.py`. Keep them thin. A step should usually call a page object or utility, not contain raw Selenium code.

Add page actions in `src/pages/*.py`. This is where Selenium interactions belong.

Add XPaths or selectors in `config/locators.yaml`. Use placeholders for parametrized locators:

```yaml
inventory_page:
  add_to_cart_by_name: "xpath=//div[.//div[normalize-space()='{product_name}']]//button"
```

Add data in `config/test_data.yaml`:

```yaml
products:
  backpack:
    name: "Sauce Labs Backpack"
```

Use that data in steps:

```python
product = context.test_data.get("products", "backpack")
```

## Reporting

Behave writes:

- JSON: `reports/behave.json`
- JUnit XML: `reports/junit/`
- Screenshots on failures: `reports/screenshots/`
- HTML summary: `reports/html/automation-report.html`
- Execution logs: `reports/logs/automation.log`

Generate the HTML report manually:

```powershell
python -m src.utils.report_generator
```

Email the report after SMTP values are set in `.env`:

```powershell
python -m src.utils.email_report
```

## Debugging Failures

Start with the log file:

```powershell
Get-Content reports/logs/automation.log -Tail 80
```

The framework raises readable errors for the common failure points:

- `TestDataError`: check `config/test_data.yaml`. The error shows the requested path, missing key, parent path, and available keys.
- `LocatorError`: check `config/locators.yaml`. The error shows the page section, locator key, raw locator, missing placeholder, and provided parameters.
- `PageActionError`: check the current page state and locator. The error shows the page object, locator key, resolved Selenium locator, parameters, and timeout.

Example locator placeholder problem:

```text
Locator placeholder value was not provided.
  Locator: cart_page.social_media_icon_by_name
  Missing placeholder(s): social_media_name
  Provided parameter(s): icon_name
```

That means the placeholder in `config/locators.yaml` and the keyword argument passed from the page object do not match.

## GitLab CI

The `.gitlab-ci.yml` file installs Python dependencies, installs Chrome, runs the UI BDD tests headlessly, generates the HTML report, and publishes the `reports/` folder as an artifact.

## Current Sample Tests

- Login as a standard user
- Add a product to the cart and verify it appears in the cart

The sample tests use [SauceDemo](https://www.saucedemo.com/) because it is a public site designed for UI automation practice.
