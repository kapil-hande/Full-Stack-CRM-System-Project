# Requirements → Implementation Map

The supplied project describes the workflow Enquiry → Calling → Follow-up → Admission → Reports and roles Admin, Counselor and Manager. See the supplied synopsis.

## Lead management
- Enquiry model stores student identity, contact, source, course, counselor, status and remarks.
- Duplicate mobile numbers are rejected on create.
- Status history is recorded in ActivityLog.

## Follow-up
- Followup stores scheduled datetime, mode, status, remarks and creator.
- Dashboard counts today's and overdue pending follow-ups.

## Dashboard
KPIs: today's new enquiries, today's follow-ups, missed follow-ups, admissions, pending leads, calls and conversion percentage.

## Admission
Admission records admission number, selected course, batch, fees, payment status, admission date and generated student ID. Creating an admission automatically changes the lead status to CONVERTED.

## Reports
Dashboard endpoint provides status-wise, source-wise and course-wise aggregates.

## Diagrams
The supplied ER/database visuals informed Users, Enquiries, Call Records, Followups, Courses, Admissions and Payments relationships. The activity/use-case visuals informed role actions such as add enquiry, add call, schedule follow-up, update follow-up, convert admission, record payment, manage users/courses and export/report workflows.
