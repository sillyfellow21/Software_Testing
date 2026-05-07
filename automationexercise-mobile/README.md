# AutomationExercise Mobile Manual Testing

![CI](https://github.com/sillyfellow21/Software_Testing/actions/workflows/automationexercise-mobile-ci.yml/badge.svg)

## Scope
Home/Nav, Product Search, Product Detail + Cart, Contact form.

## Tech stack
- Manual testing with Chrome DevTools device emulation
- pytest + requests (availability smoke)

## How to run
1. `python -m venv .venv`
2. `\.venv\Scripts\Activate`
3. `python -m pip install -r requirements.txt`
4. `pytest -q`

## Test coverage summary
- Mobile navigation and menu behavior
- Product search and detail view
- Cart add/remove and quantity updates
- Contact form submission

## Evidence
- Add screenshots under evidence/device-emulation
- Update evidence/evidence-index.md

## What I learned
- Mobile-first validation using emulation
- Capturing and organizing test evidence
- Clear bug reporting for UI issues
