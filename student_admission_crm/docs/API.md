# REST API quick reference
All endpoints except token require `Authorization: Bearer <access-token>`.

## Auth
POST `/api/token/` `{username,password}` → `{access,refresh}`.

## Core
GET/POST `/api/enquiries/`
GET/PATCH/DELETE `/api/enquiries/{id}/`
GET/POST `/api/calls/`
GET/POST `/api/followups/`
GET/POST `/api/admissions/`
GET/POST `/api/payments/`
GET/POST `/api/courses/`
GET `/api/activities/`
GET `/api/dashboard/`
GET `/api/users/`

## Example enquiry
```json
{"enquiry_id":"ENQ-1001","student_name":"Rahul Patil","phone":"9876543210","email":"rahul@example.com","city":"Pune","source":"WEBSITE","course":1,"status":"NEW","remarks":"Interested in demo"}
```
