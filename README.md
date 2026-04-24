# Ledgerly

## Project Overview

**Ledgerly** is a secure, M-Pesa-connected ledger and audit platform for Kenyan Chamas, table-banking groups, welfare groups, investment groups, and small SACCO-like community organizations.

Ledgerly helps groups track contributions, repayments, welfare funds, fines, withdrawals, member balances, and financial reports in a transparent and tamper-resistant way.

Ledgerly is **not** a bank, SACCO, lender, microfinance institution, wallet provider, or investment company. It does not hold customer funds, issue loans, provide credit, or invest money on behalf of users. It only provides software for tracking, reconciliation, reporting, alerts, and audit support.

---

## Problem Statement

Many Kenyan Chamas and savings groups still rely on manual or semi-manual record keeping through notebooks, Excel sheets, WhatsApp messages, M-Pesa screenshots, and treasurer-managed records.

This creates several problems:

- Payment records can be lost or entered incorrectly.
- Members may dispute whether they contributed.
- Treasurers spend too much time reconciling payments.
- Group balances are not always visible to all members.
- Withdrawals may happen without timely visibility.
- Annual audits are stressful because records are scattered.
- Treasurer handovers are difficult when records are stored in books, phones, or spreadsheets.
- Trust between members can reduce when records are unclear.

Ledgerly solves this by creating a digital ledger where every contribution, withdrawal, fine, welfare payment, loan record, and repayment can be tracked, reconciled, reported, and audited.

---

## Main Goal

The main goal of Ledgerly is to help Chamas answer this question:

> Can every member clearly see and trust where the group’s money is?

Ledgerly achieves this by providing:

- Automated M-Pesa transaction tracking.
- Member contribution statements.
- Group fund balances.
- Arrears reports.
- Withdrawal logs.
- Audit trails.
- Real-time alerts.
- Monthly reports.
- Treasurer handover reports.

---

## Product Positioning

Ledgerly should be positioned as:

> A secure digital ledger and audit tool for Kenyan Chamas.

It should not be positioned as:

> A lending platform, bank, SACCO, wallet, or financial institution.

Correct description:

> Ledgerly helps Chamas track and audit the money they already manage through M-Pesa, bank accounts, or cash records.

---

## Target Users

Ledgerly is designed for:

1. Chama treasurers.
2. Chama chairpersons.
3. Chama secretaries.
4. Ordinary Chama members.
5. Table-banking groups.
6. Welfare groups.
7. Investment Chamas.
8. Small SACCO-like community groups.
9. Bookkeepers or auditors serving Chamas.
10. NGOs or community programs supporting savings groups.

---

## Core Chama Roles

Ledgerly should support role-based access.

| Role | Description | Main Permissions |
|---|---|---|
| Chairperson | Oversees group activities | View dashboards, approve records, view reports |
| Treasurer | Manages financial records | Record transactions, reconcile M-Pesa payments, generate reports |
| Secretary | Handles meetings and records | Record meetings, attendance, minutes, fines |
| Member | Contributes and views personal records | View own statement, receive alerts, view group summaries |
| Auditor | External or internal reviewer | Read-only access to reports and audit logs |
| Admin | Platform-level administrator | Manage system settings and support users |

---

## Core Features

### 1. Chama Management

Users should be able to:

- Create a Chama.
- Add members.
- Assign roles.
- Set contribution rules.
- Activate or deactivate members.
- Configure group settings.
- View group dashboard.

---

### 2. Fund Management

A Chama may have several separate funds. Ledgerly should allow each group to create and manage multiple funds.

Examples:

- Monthly contribution fund.
- Welfare fund.
- Investment fund.
- Loan fund.
- Fines fund.
- Emergency fund.
- Merry-go-round fund.
- Custom fund.

Each fund should have:

- Name.
- Type.
- Balance.
- Description.
- Created date.
- Linked transactions.

---

### 3. Contribution Tracking

Ledgerly should track:

- Member contributions.
- Amount paid.
- Payment date.
- Payment method.
- M-Pesa reference.
- Fund contributed to.
- Paid/unpaid status.
- Arrears.
- Member contribution history.

---

### 4. M-Pesa Integration

Ledgerly should integrate with Safaricom Daraja API.

Initial M-Pesa features:

- STK Push.
- C2B confirmation callback.
- C2B validation callback.
- M-Pesa receipt number storage.
- Phone number matching.
- Account reference matching.
- Duplicate transaction prevention.
- Failed payment handling.
- Raw callback payload storage.

Important:

Ledgerly should not hold money. Payments should go directly to the Chama’s own M-Pesa PayBill, Till, or bank-linked account.

Ledgerly only records and reconciles the transaction.

---

### 5. Loan Tracking

Ledgerly may track loans issued by the Chama, but Ledgerly must not issue loans itself.

Loan tracking should include:

- Borrower.
- Principal amount.
- Interest rate.
- Due date.
- Repayment schedule.
- Amount repaid.
- Outstanding balance.
- Penalties.
- Loan status.

Important rule:

> Ledgerly can track a loan, but Ledgerly must not give a loan.

---

### 6. Welfare Fund Tracking

Ledgerly should support welfare collections and payouts.

Welfare features:

- Welfare contribution tracking.
- Welfare claims.
- Welfare payouts.
- Beneficiary/member affected.
- Reason for payout.
- Approval record.
- Remaining welfare balance.

---

### 7. Fines and Penalties

Ledgerly should support fines such as:

- Late contribution fine.
- Missed meeting fine.
- Late arrival fine.
- Phone ringing during meeting fine.
- Custom fine.

Fine features:

- Member fined.
- Fine reason.
- Amount.
- Due date.
- Paid/unpaid status.
- Linked payment transaction.

---

### 8. Withdrawals

Ledgerly should track withdrawals from group funds.

Withdrawal records should include:

- Fund withdrawn from.
- Amount.
- Purpose.
- Requested by.
- Approved by.
- Date.
- M-Pesa or bank reference.
- Supporting notes.
- Status.

Withdrawal statuses:

- Pending.
- Approved.
- Rejected.
- Completed.
- Reversed.

For MVP, Ledgerly should only record withdrawals. It should not initiate actual payouts.

---

### 9. Audit Log

Ledgerly must have an immutable audit log.

The audit log should record:

- Who performed an action.
- What action was performed.
- Date and time.
- Affected record.
- Old value.
- New value.
- IP address where possible.

Important rule:

> Financial records should not be permanently deleted. If a mistake happens, create a reversal or correction entry.

---

### 10. Notifications

Ledgerly should send alerts when important events happen.

Initial notification channel:

- Telegram Bot API.

Future notification channels:

- WhatsApp Business API.
- SMS.
- Email.

Notification events:

- Contribution received.
- Member has arrears.
- Withdrawal recorded.
- Loan repayment received.
- Welfare payout recorded.
- Fine created.
- Monthly report generated.
- Suspicious transaction detected.

Example notification:

```text
Ledgerly Alert:
Mary Wanjiku has contributed KSh 1,000 to the Welfare Fund.
Current Welfare Fund Balance: KSh 15,000.
M-Pesa Ref: QD45HJK9
```

---

### 11. Reports

Ledgerly should generate reports for officials and members.

Reports should include:

* Monthly contribution report.
* Member statement.
* Arrears report.
* Fund balance report.
* Transaction history report.
* Loan report.
* Welfare report.
* Fine report.
* Withdrawal report.
* Treasurer handover report.
* Annual audit report.

Reports should be exportable as:

* PDF.
* Excel.
* CSV.

---

## MVP Scope

The first version of Ledgerly should focus on the core trust and transparency problem.

### MVP Features

The MVP should include:

1. User authentication.
2. Chama creation.
3. Member management.
4. Role-based permissions.
5. Fund management.
6. Manual contribution recording.
7. Member statements.
8. Group dashboard.
9. M-Pesa sandbox integration.
10. C2B confirmation callback.
11. STK Push.
12. Telegram alerts.
13. Audit log.
14. Basic reports.
15. Treasurer handover report.

---

## Features Not Included in MVP

Do not build these in the first version:

* Wallet system.
* Loan disbursement by Ledgerly.
* Automated payouts.
* Investment marketplace.
* Full SACCO management system.
* AI anomaly detection.
* Mobile app.
* White-label system.
* Complex accounting integrations.
* WhatsApp API.
* SMS gateway.
* Bank integrations.

These can be added later after MVP validation.

---

## Recommended Tech Stack

| Layer                  | Technology            |
| ---------------------- | --------------------- |
| Frontend               | React.js              |
| Styling                | Tailwind CSS          |
| Backend                | Django                |
| API Framework          | Django REST Framework |
| Database               | Supabase PostgreSQL   |
| Authentication         | JWT                   |
| Payment Integration    | Safaricom Daraja API  |
| Notifications          | Telegram Bot API      |
| Backend Hosting        | Render                |
| Frontend Hosting       | Vercel                |
| Version Control        | GitHub                |
| API Testing            | Postman               |
| Documentation          | Swagger / OpenAPI     |
| Environment Management | `.env` files          |

---

## System Architecture

```text
React Frontend
      |
      v
Django REST API
      |
      v
Supabase PostgreSQL
      |
      +-------------------> Safaricom Daraja API
      |
      +-------------------> Telegram Bot API
      |
      +-------------------> Report Generator
```

---

## Main Backend Modules

The Django backend should be organized into the following apps:

```text
accounts
chamas
members
funds
transactions
mpesa
loans
welfare
fines
withdrawals
notifications
reports
audit
```

---

## Suggested Django Apps

### accounts

Handles:

* User registration.
* Login.
* JWT authentication.
* Password reset.
* User profile.

### chamas

Handles:

* Chama creation.
* Chama settings.
* Group configuration.

### members

Handles:

* Chama membership.
* Member roles.
* Member status.
* Member statements.

### funds

Handles:

* Different group funds.
* Fund balances.
* Fund transactions.

### transactions

Handles:

* Contributions.
* Repayments.
* Withdrawals.
* Fines.
* Reversals.
* Adjustments.

### mpesa

Handles:

* Daraja authentication.
* STK Push.
* C2B confirmation.
* C2B validation.
* Raw M-Pesa callbacks.
* Transaction matching.

### loans

Handles:

* Loan records issued by the Chama.
* Repayment tracking.
* Interest calculation.
* Penalty tracking.

### welfare

Handles:

* Welfare contributions.
* Welfare claims.
* Welfare payouts.

### fines

Handles:

* Member fines.
* Penalty rules.
* Fine payments.

### withdrawals

Handles:

* Withdrawal records.
* Approval tracking.
* Withdrawal reporting.

### notifications

Handles:

* Telegram alerts.
* Notification preferences.
* Notification history.

### reports

Handles:

* PDF reports.
* Excel exports.
* CSV exports.
* Treasurer handover reports.

### audit

Handles:

* Immutable audit logs.
* User actions.
* Record changes.

---

## Core Database Models

### User

Represents a person who can log in.

Fields:

```text
id
full_name
email
phone_number
password_hash
is_active
is_staff
created_at
updated_at
```

---

### Chama

Represents a Chama or community savings group.

Fields:

```text
id
name
description
registration_status
location
created_by
created_at
updated_at
```

---

### Member

Links a User to a Chama.

Fields:

```text
id
user
chama
role
member_number
status
joined_at
created_at
updated_at
```

Roles:

```text
chairperson
treasurer
secretary
member
auditor
```

Statuses:

```text
active
inactive
suspended
exited
```

---

### Fund

Represents a financial pool inside a Chama.

Fields:

```text
id
chama
name
fund_type
description
balance
created_at
updated_at
```

Fund types:

```text
monthly_contribution
welfare
investment
loan
fines
emergency
merry_go_round
other
```

---

### Transaction

Central financial record.

Fields:

```text
id
chama
fund
member
transaction_type
amount
description
reference_code
source
status
created_by
created_at
updated_at
```

Transaction types:

```text
contribution
loan_record
loan_repayment
fine_payment
welfare_contribution
welfare_payout
withdrawal
adjustment
reversal
```

Sources:

```text
manual
mpesa
bank
cash
import
```

Statuses:

```text
pending
confirmed
failed
reversed
cancelled
```

---

### MpesaTransaction

Stores M-Pesa callback data.

Fields:

```text
id
mpesa_receipt_number
phone_number
amount
transaction_date
account_reference
merchant_request_id
checkout_request_id
raw_payload
matched_member
matched_transaction
status
created_at
updated_at
```

---

### LoanRecord

Tracks loans issued by the Chama.

Fields:

```text
id
chama
fund
member
principal_amount
interest_rate
interest_type
total_expected_amount
amount_repaid
outstanding_balance
issue_date
due_date
status
created_by
created_at
updated_at
```

Statuses:

```text
active
fully_paid
overdue
written_off
cancelled
```

---

### LoanRepayment

Tracks repayments for Chama-issued loans.

Fields:

```text
id
loan
transaction
amount
payment_date
created_at
```

---

### Fine

Tracks member fines.

Fields:

```text
id
chama
member
reason
amount
due_date
status
transaction
created_by
created_at
updated_at
```

Statuses:

```text
unpaid
paid
waived
cancelled
```

---

### Withdrawal

Tracks withdrawals from group funds.

Fields:

```text
id
chama
fund
amount
purpose
requested_by
approved_by
reference_code
status
created_at
updated_at
```

Statuses:

```text
pending
approved
rejected
completed
reversed
```

---

### Meeting

Tracks Chama meetings.

Fields:

```text
id
chama
title
meeting_date
location
minutes
recorded_by
created_at
updated_at
```

---

### Notification

Tracks sent alerts.

Fields:

```text
id
chama
member
notification_type
channel
message
status
sent_at
created_at
```

Channels:

```text
telegram
sms
whatsapp
email
in_app
```

---

### AuditLog

Tracks system activity.

Fields:

```text
id
user
chama
action
model_name
object_id
old_value
new_value
ip_address
created_at
```

---

## API Endpoints

### Authentication

```http
POST /api/auth/register/
POST /api/auth/login/
POST /api/auth/logout/
POST /api/auth/token/refresh/
GET  /api/auth/me/
PATCH /api/auth/me/
```

---

### Chamas

```http
POST /api/chamas/
GET  /api/chamas/
GET  /api/chamas/{id}/
PATCH /api/chamas/{id}/
DELETE /api/chamas/{id}/
```

---

### Members

```http
POST /api/chamas/{chama_id}/members/
GET  /api/chamas/{chama_id}/members/
GET  /api/members/{id}/
PATCH /api/members/{id}/
GET  /api/members/{id}/statement/
```

---

### Funds

```http
POST /api/chamas/{chama_id}/funds/
GET  /api/chamas/{chama_id}/funds/
GET  /api/funds/{id}/
PATCH /api/funds/{id}/
GET  /api/funds/{id}/transactions/
```

---

### Transactions

```http
POST /api/transactions/
GET  /api/chamas/{chama_id}/transactions/
GET  /api/transactions/{id}/
POST /api/transactions/{id}/reverse/
GET  /api/chamas/{chama_id}/arrears/
```

---

### M-Pesa

```http
POST /api/mpesa/stk-push/
POST /api/mpesa/callback/
POST /api/mpesa/c2b/confirmation/
POST /api/mpesa/c2b/validation/
GET  /api/mpesa/transactions/
```

---

### Loans

```http
POST /api/loans/
GET  /api/chamas/{chama_id}/loans/
GET  /api/loans/{id}/
POST /api/loans/{id}/repayments/
PATCH /api/loans/{id}/
```

---

### Fines

```http
POST /api/fines/
GET  /api/chamas/{chama_id}/fines/
GET  /api/fines/{id}/
PATCH /api/fines/{id}/
```

---

### Welfare

```http
POST /api/welfare/claims/
GET  /api/chamas/{chama_id}/welfare/
POST /api/welfare/payouts/
```

---

### Withdrawals

```http
POST /api/withdrawals/
GET  /api/chamas/{chama_id}/withdrawals/
PATCH /api/withdrawals/{id}/approve/
PATCH /api/withdrawals/{id}/reject/
```

---

### Reports

```http
GET /api/reports/monthly/
GET /api/reports/member-statement/
GET /api/reports/arrears/
GET /api/reports/fund-balances/
GET /api/reports/audit-log/
GET /api/reports/treasurer-handover/
```

---

## Frontend Pages

The React frontend should include:

```text
Landing Page
Register Page
Login Page
Dashboard
Chama List Page
Chama Detail Page
Members Page
Member Statement Page
Funds Page
Transactions Page
M-Pesa Transactions Page
Loans Page
Fines Page
Welfare Page
Withdrawals Page
Reports Page
Settings Page
Audit Log Page
```

---

## Dashboard Requirements

The dashboard should show:

* Total Chama balance.
* Fund balances.
* Total contributions this month.
* Paid members.
* Unpaid members.
* Arrears total.
* Recent transactions.
* Recent withdrawals.
* Alerts.
* Reports shortcut.

The dashboard should answer:

```text
How much money do we have?
Who has paid?
Who has not paid?
What money came in?
What money went out?
Who approved it?
Can I download a report?
```

---

## Implementation Order

Build the project in this order:

```text
1. Set up Django backend.
2. Set up Supabase PostgreSQL.
3. Set up Django REST Framework.
4. Set up JWT authentication.
5. Create User model and authentication endpoints.
6. Create Chama model and API.
7. Create Member model and API.
8. Create Fund model and API.
9. Create Transaction model and API.
10. Implement manual contribution recording.
11. Implement member statements.
12. Implement fund balance calculations.
13. Implement audit logging.
14. Build React frontend structure.
15. Build authentication pages.
16. Build Chama dashboard.
17. Build member management UI.
18. Build fund management UI.
19. Build transactions UI.
20. Add report generation.
21. Add M-Pesa Daraja sandbox integration.
22. Add STK Push.
23. Add C2B confirmation callback.
24. Add M-Pesa transaction matching.
25. Add Telegram notifications.
26. Add testing.
27. Add security hardening.
28. Deploy backend to Render.
29. Deploy frontend to Vercel.
30. Run pilot with real Chamas.
```

---

## Important Business Rules

### Rule 1: Ledgerly does not hold money

All money should move directly between members and the Chama’s own payment account.

```text
Member -> Chama M-Pesa PayBill/Till/Bank Account
Ledgerly -> Records and reconciles only
```

---

### Rule 2: Do not delete financial records

Financial records should not be deleted.

If a mistake happens, create:

```text
reversal transaction
correction transaction
audit log entry
```

---

### Rule 3: Every transaction must belong to a fund

Each transaction must be linked to a specific fund.

Example:

```text
Mary pays KSh 1,000 -> Welfare Fund
John pays KSh 2,000 -> Investment Fund
Grace pays KSh 500 -> Fines Fund
```

---

### Rule 4: M-Pesa callbacks must be idempotent

The system must prevent duplicate M-Pesa records.

Use:

```text
mpesa_receipt_number
checkout_request_id
merchant_request_id
```

to detect duplicates.

---

### Rule 5: Role-based access is required

Members should not access records from Chamas they do not belong to.

Permissions should be enforced at API level.

---

### Rule 6: Sensitive data must be protected

Protect:

* Passwords.
* Phone numbers.
* M-Pesa references.
* API keys.
* Financial records.
* Member data.

Use:

* HTTPS.
* Environment variables.
* Secure password hashing.
* JWT security.
* Role-based access.
* Database backups.
* Audit logs.

---

## Security Requirements

Implement:

* Password hashing.
* JWT authentication.
* Refresh tokens.
* Role-based authorization.
* Input validation.
* CORS configuration.
* Rate limiting.
* Secure environment variables.
* Encrypted API keys where possible.
* Audit logs.
* Database backups.
* HTTPS in production.
* Duplicate callback protection.
* Error logging.

---

## Compliance Disclaimer

Ledgerly must include this statement in the app, documentation, and terms:

```text
Ledgerly is not a bank, SACCO, microfinance institution, lender, wallet provider, payment service provider, or investment company. Ledgerly does not hold customer funds, issue loans, provide credit, or invest money on behalf of users. Ledgerly only provides software for record keeping, reconciliation, reporting, notifications, and audit support.
```

---

## Environment Variables

The backend should use environment variables such as:

```env
SECRET_KEY=
DEBUG=
DATABASE_NAME=
DATABASE_USER=
DATABASE_PASSWORD=
DATABASE_HOST=
DATABASE_PORT=

JWT_SECRET_KEY=

MPESA_CONSUMER_KEY=
MPESA_CONSUMER_SECRET=
MPESA_SHORTCODE=
MPESA_PASSKEY=
MPESA_CALLBACK_URL=
MPESA_ENVIRONMENT=sandbox

TELEGRAM_BOT_TOKEN=

FRONTEND_URL=
BACKEND_URL=
```

---

## Suggested Folder Structure

### Backend

```text
ledgerly-backend/
├── manage.py
├── requirements.txt
├── .env.example
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/
├── chamas/
├── members/
├── funds/
├── transactions/
├── mpesa/
├── loans/
├── welfare/
├── fines/
├── withdrawals/
├── notifications/
├── reports/
└── audit/
```

---

### Frontend

```text
ledgerly-frontend/
├── package.json
├── .env.example
├── src/
│   ├── main.jsx
│   ├── App.jsx
│   ├── api/
│   ├── components/
│   ├── pages/
│   ├── layouts/
│   ├── hooks/
│   ├── context/
│   └── utils/
```

---

## MVP Success Criteria

The MVP is successful if:

* A user can register and log in.
* A treasurer can create a Chama.
* A treasurer can add members.
* A treasurer can create funds.
* A treasurer can record contributions.
* Members can view their statements.
* Officials can view fund balances.
* Reports can be exported.
* M-Pesa sandbox payments can be recorded.
* Telegram alerts can be sent.
* Audit logs are created.
* Records cannot be secretly deleted.
* At least 3 real Chamas agree to test the system.
* At least 1 Chama is willing to pay after the pilot.

---

## Pilot Plan

Run a pilot with:

```text
3 to 5 Chamas
30 to 100 total members
At least 100 transactions
At least 5 generated reports
At least 3 treasurers interviewed after testing
```

Measure:

* Time saved during reconciliation.
* Number of payment disputes.
* Treasurer satisfaction.
* Member trust.
* Willingness to pay.
* Most requested features.
* Confusing parts of the system.

---

## Pricing Model

Suggested pricing:

| Plan       | Target User                     | Price            |
| ---------- | ------------------------------- | ---------------- |
| Free Trial | Testing groups                  | 30 days          |
| Starter    | Small Chamas                    | KSh 500/month    |
| Trust Pro  | Active Chamas                   | KSh 1,500/month  |
| Audit Plus | Investment/Table-banking groups | KSh 3,000/month  |
| Enterprise | Larger groups                   | KSh 5,000+/month |

One-time services:

| Service                   | Price              |
| ------------------------- | ------------------ |
| 6-month audit report      | KSh 2,000 - 5,000  |
| 12-month audit report     | KSh 5,000 - 10,000 |
| Treasurer handover report | KSh 2,000 - 7,000  |
| Setup and onboarding      | KSh 1,000 - 5,000  |

---

## Future Features

After MVP validation, add:

* WhatsApp notifications.
* SMS reminders.
* Meeting attendance.
* Meeting minutes.
* Automated fines.
* Merry-go-round payout schedule.
* Advanced loan tracking.
* Withdrawal approval workflows.
* Bank statement import.
* Excel import.
* Mobile-first PWA.
* AI anomaly detection.
* White-label version.
* Auditor portal.
* Advanced SACCO-lite reporting.

---

## Development Timeline

Estimated timeline:

| Phase                   | Duration    |
| ----------------------- | ----------- |
| Project definition      | 1 week      |
| Field validation        | 2 - 3 weeks |
| MVP design              | 1 - 2 weeks |
| Backend development     | 4 - 6 weeks |
| Frontend development    | 4 - 6 weeks |
| M-Pesa integration      | 2 - 3 weeks |
| Notifications           | 1 - 2 weeks |
| Security and compliance | 2 - 3 weeks |
| Testing                 | 2 - 3 weeks |
| Pilot launch            | 4 - 6 weeks |

Estimated MVP duration:

```text
3 to 5 months
```

Estimated polished product duration:

```text
6 to 9 months
```

---

## GitHub Copilot Implementation Instruction

Use this project description to generate the Ledgerly application.

Build a full-stack web application using:

* Django REST Framework backend.
* Supabase PostgreSQL database.
* React frontend.
* JWT authentication.
* Safaricom Daraja API integration.
* Telegram Bot API notifications.
* Role-based permissions.
* Audit logs.
* Report generation.

The application should help Kenyan Chamas track contributions, funds, member statements, loans issued by the Chama, repayments, welfare funds, fines, withdrawals, and reports.

The application must not implement a wallet, lending system, investment system, or money custody system. Ledgerly only records, reconciles, reports, and alerts.

Start by building:

1. Backend models.
2. API serializers.
3. API views.
4. URL routes.
5. Authentication.
6. Role permissions.
7. Manual transaction recording.
8. Fund balance logic.
9. Member statements.
10. Audit logging.
11. React dashboard.
12. M-Pesa sandbox integration.
13. Telegram alerts.
14. Reports.

Prioritize correctness, security, and clean project structure.

---

## Final Product Vision

Ledgerly should become the trusted financial visibility layer for Kenyan Chamas.

Its core promise is:

> Every member can see and trust the group’s money records.
