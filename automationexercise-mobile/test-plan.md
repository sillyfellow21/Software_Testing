Title: AutomationExercise Mobile Test Plan
Product: https://www.automationexercise.com

Scope
- In scope: Home/Nav, Product Search, Product Detail + Cart, Contact form
- Out of scope: Payments, account management

Approach
- Manual execution using Chrome DevTools device emulation
- Evidence screenshots per key flow
- Simple smoke availability check with pytest

Environment
- Browsers: Chrome latest
- Devices: iPhone 12, Pixel 7 (emulated)

Risks
- Responsive layout differences by device
- Public demo downtime or captcha changes

Schedule
- Day 1: Plan and test cases
- Day 2: Manual execution + evidence
- Day 3: Bugs and docs
