Title: Petstore API Test Plan
Product: https://petstore.swagger.io

Scope
- In scope: Pet CRUD, Store inventory, User auth
- Out of scope: Performance, rate limits, security

Approach
- Postman collection with Newman in CI
- Python contract tests with jsonschema
- Regression pack defined in regression-suite.md

Environment
- Base URL: https://petstore.swagger.io/v2

Risks
- Public API instability
- Test data collisions

Schedule
- Day 1: Plan and test cases
- Day 2: Postman + contract tests
- Day 3: Bugs and docs
