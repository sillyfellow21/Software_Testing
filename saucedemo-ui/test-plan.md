Title: SauceDemo UI Test Plan
Product: https://www.saucedemo.com

Scope
- In scope: Auth, Inventory, Cart, Checkout
- Out of scope: Payment processing, backend performance, admin features

Approach
- Manual test cases for functional coverage
- Automated smoke tests with Selenium + pytest
- Regression pack defined in regression-suite.md

Environment
- Browser: Chrome (headless in CI)
- Test users: standard_user, locked_out_user, problem_user

Risks
- Public demo instability or data reset
- Visual defects vary by user type

Schedule
- Day 1: Plan and test cases
- Day 2: Automation + smoke
- Day 3: Bugs and docs
