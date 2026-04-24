# Database Schema

Ledgerly uses Django ORM models backed by Supabase PostgreSQL. The schema is organized so the accounting layer can support double-entry bookkeeping while still keeping business entities simple in version 1.

## Database Design Overview

- Business tables use UUID primary keys.
- Financial records are soft-state driven using statuses instead of deletes.
- Money fields use `DecimalField(max_digits=14, decimal_places=2)`.
- Lookup-heavy columns such as `status`, `created_at`, `phone_number`, and transaction references are indexed.
- Django migrations own schema evolution.

## App and Model Map

- `accounts`: custom `User` model with UUID primary key, phone number, role, verification flag, and timestamps.
- `groups`: `Group` model for Chamas, SACCOs, and community savings groups.
- `members`: `Member` model for group membership records, including offline members without accounts.
- `ledger`: `FinancialAccount`, `LedgerTransaction`, `LedgerEntry`, `Contribution`, `Withdrawal`, `Expense`, and `Penalty`.
- `mpesa`: `MpesaTransaction` and `MpesaReconciliation`.
- `audit`: `AuditLog`.
- `notifications`: `Notification`.
- `analytics`: `AnomalyFlag`.

## Double-Entry Ledger Structure

The `ledger` app stores the accounting core:

- `FinancialAccount` defines the chart of accounts.
- `LedgerTransaction` captures the high-level business transaction.
- `LedgerEntry` records the debit and credit lines for each transaction.

This structure allows Ledgerly to validate whether a transaction is balanced using `total_debits()`, `total_credits()`, and `is_balanced()` without enforcing advanced accounting constraints too early.

## M-Pesa Reconciliation Tables

The `mpesa` app stores raw Safaricom transaction callbacks first:

- `MpesaTransaction` stores the raw payload, transaction code, amount, phone number, and status.
- `MpesaReconciliation` links the raw M-Pesa payment to a `LedgerTransaction`, `Contribution`, or both.

This makes it possible to reconcile payments later without losing the original callback data.

## Audit Logs

The `audit` app stores tamper-resistant action history:

- Actor
- Group
- Action type
- Entity type and entity ID
- Description
- IP address and user agent where available
- JSON metadata

Financial records should be reversed or corrected instead of permanently deleted.

## Future Analytics and Anomaly Detection

The `analytics` app provides a placeholder `AnomalyFlag` model for future detection of suspicious or unusual activity such as duplicate payments, unmatched payments, and frequent reversals.

## Supabase PostgreSQL

Use Supabase PostgreSQL as the hosted database and connect Django through `DATABASE_URL`. Django migrations manage schema changes.
