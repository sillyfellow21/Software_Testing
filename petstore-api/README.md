# Petstore API Testing

![CI](https://github.com/sillyfellow21/Software_Testing/actions/workflows/petstore-api-ci.yml/badge.svg)

## Scope
Pet CRUD, Store inventory, User auth.

## Tech stack
- Postman + Newman
- pytest + requests
- jsonschema

## How to run
1. `python -m venv .venv`
2. `\.venv\Scripts\Activate`
3. `python -m pip install -r requirements.txt`
4. `npm install -g newman newman-reporter-htmlextra`
5. `newman run postman/petstore_collection.json -e postman/petstore_environment.json -r cli,htmlextra --reporter-htmlextra-export newman/report.html`
6. `pytest -q`

## Test coverage summary
- Pet CRUD and find by status
- Store inventory
- User create and login
- Contract validation for key responses

## What I learned
- API test design and request chaining
- Newman reports in CI
- Schema validation for contracts
