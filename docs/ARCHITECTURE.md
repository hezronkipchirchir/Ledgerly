# Architecture

Ledgerly uses a full-stack architecture:
- Frontend: React (Vite)
- Backend: Django + DRF
- Database: Supabase PostgreSQL (hosted)
- Integrations: Safaricom Daraja (M-Pesa), Telegram
- Security: Django JWT, role-based permissions, audit logging

Design principles:
- Modular app boundaries
- Environment-based configuration
- Double-entry ledger-ready domain model
- Analytics hooks for future anomaly detection

Authentication note:
- Django handles authentication using JWT.
- Supabase Auth is not enabled in this phase.

## Data Layer

The backend data layer uses the Django ORM connected to Supabase PostgreSQL through `DATABASE_URL`.

Core financial behavior is modeled in the `ledger` app:
- `LedgerTransaction` represents the business transaction.
- `LedgerEntry` represents debit and credit lines.
- `FinancialAccount` represents the chart of accounts.

This lets Ledgerly support double-entry bookkeeping without overcomplicating the first version.

## Payment and Reconciliation Flow

M-Pesa payments are stored as raw transaction records first in the `mpesa` app.
They are then matched to ledger records or contributions through reconciliation records.

The flow is:

1. Receive raw M-Pesa transaction data.
2. Persist it as `MpesaTransaction`.
3. Match it to a contribution or ledger transaction.
4. Save the match in `MpesaReconciliation`.
5. Mark the accounting record as confirmed or reconciled.

## Operational Records

- `accounts` stores the user identity model and role flags.
- `groups` stores Chama/SACCO/community group profiles.
- `members` stores membership records, including offline members.
- `audit` stores system actions and record changes.
- `notifications` stores outbound notification history.
- `analytics` stores future anomaly flags.
