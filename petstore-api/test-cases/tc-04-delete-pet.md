Title: Delete pet
Preconditions:
- Pet exists
Steps:
1. DELETE /pet/{petId}
2. GET /pet/{petId}
Expected:
- Delete returns 200 and subsequent GET returns 404
Actual:
Status:
Severity:
