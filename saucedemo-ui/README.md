# SauceDemo UI Testing

![CI](https://github.com/sillyfellow21/Software_Testing/actions/workflows/saucedemo-ui-ci.yml/badge.svg)

## Scope
Auth, Inventory, Cart, Checkout.

## Tech stack
- Selenium 4
- pytest
- pytest-html

## How to run
1. `python -m venv .venv`
2. `\.venv\Scripts\Activate`
3. `python -m pip install -r requirements.txt`
4. `pytest -q --html=reports/pytest-report.html --self-contained-html`

## Test coverage summary
- Login valid/invalid/locked out
- Add/remove items and cart badge
- Checkout validation and success
- Inventory sorting and logout

## What I learned
- Page Object Model structure
- Stable locators and UI synchronization
- Smoke and regression selection
- Bug reporting with clear steps
