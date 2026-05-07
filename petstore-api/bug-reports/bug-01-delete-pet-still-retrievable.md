Summary: Deleted pet can still be retrieved
Environment: Petstore API v2
Steps:
1. Create a pet
2. DELETE /pet/{petId}
3. GET /pet/{petId}
Expected:
- GET returns 404 after deletion
Actual:
- GET returns 200 with pet data
Severity: High
Priority: Medium
Evidence:
- Request/response logs needed
