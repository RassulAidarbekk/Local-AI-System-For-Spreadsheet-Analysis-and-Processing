# API examples (design for sprint 1-3, not implemented yet)
All requests need `Authorization: Bearer <token>`. Errors: 401 no or bad token, 404 not found or not yours, 413 too large, 415 wrong type.

| Method and path | Request | Response |
|---|---|---|
| POST /api/v1/files | multipart file | 201 `{"file_id": 7, "sha256": "..."}` |
| GET /api/v1/files/7/schema | - | 200 `{"sheets": [{"sheet": "data", "rows": 6, "columns": [{"name": "region", "type": "object"}]}]}` |
| POST /api/v1/files/7/questions | `{"question": "Total amount by region?"}` | 200 `{"status": "ok", "result": {...}, "code": "...", "verified": null, "notice": "AI-generated, please check"}` |
| GET /api/v1/files/7/results/3 | - | 200 new xlsx file |
| DELETE /api/v1/files/7 | - | 204 |
| POST /api/v1/admin/users | `{"name": "user1", "role": "user"}` | 201 `{"token": "shown once"}` |
| GET /api/v1/admin/log?user=1 | - | 200 `[{"at": "...", "file_id": 7, "question": "...", "code": "...", "outcome": "ok"}]` |

A blocked request returns 200 with `{"status": "blocked", "error": "import of 'os' is not allowed", "code": "..."}`.
