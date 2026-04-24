import uuid

from decimal import Decimal

from django.conf import settings
from django.db import models
from django.db.models import Sum
from django.utils import timezone

from apps.groups.models import Group
from apps.members.models import Member


class FinancialAccount(models.Model):
	class AccountType(models.TextChoices):
		ASSET = "ASSET", "Asset"
		LIABILITY = "LIABILITY", "Liability"
		EQUITY = "EQUITY", "Equity"
		INCOME = "INCOME", "Income"
		EXPENSE = "EXPENSE", "Expense"

	class Status(models.TextChoices):
		ACTIVE = "ACTIVE", "Active"
		INACTIVE = "INACTIVE", "Inactive"
		ARCHIVED = "ARCHIVED", "Archived"

	id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
	group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="financial_accounts")
	name = models.CharField(max_length=255)
	code = models.CharField(max_length=50, db_index=True)
	account_type = models.CharField(max_length=20, choices=AccountType.choices, db_index=True)
	description = models.TextField(blank=True, null=True)
	is_system_account = models.BooleanField(default=False)
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE, db_index=True)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["name"]
		constraints = [
			models.UniqueConstraint(fields=["group", "code"], name="uniq_financial_account_code_per_group"),
		]
		indexes = [
			models.Index(fields=["group"]),
			models.Index(fields=["status"]),
			models.Index(fields=["created_at"]),
		]

	def __str__(self):
		return f"{self.code} - {self.name}"


class LedgerTransaction(models.Model):
	class TransactionType(models.TextChoices):
		CONTRIBUTION = "CONTRIBUTION", "Contribution"
		WITHDRAWAL = "WITHDRAWAL", "Withdrawal"
		EXPENSE = "EXPENSE", "Expense"
		PENALTY = "PENALTY", "Penalty"
		LOAN_REPAYMENT = "LOAN_REPAYMENT", "Loan Repayment"
		TRANSFER = "TRANSFER", "Transfer"
		ADJUSTMENT = "ADJUSTMENT", "Adjustment"
		MPESA_PAYMENT = "MPESA_PAYMENT", "M-Pesa Payment"

	class Status(models.TextChoices):
		DRAFT = "DRAFT", "Draft"
		POSTED = "POSTED", "Posted"
		REVERSED = "REVERSED", "Reversed"
		CANCELLED = "CANCELLED", "Cancelled"
		PENDING_RECONCILIATION = "PENDING_RECONCILIATION", "Pending Reconciliation"

	id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
	group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="ledger_transactions")
	transaction_type = models.CharField(max_length=30, choices=TransactionType.choices, db_index=True)
	reference = models.CharField(max_length=100, db_index=True)
	description = models.TextField(blank=True)
	member = models.ForeignKey(
		Member,
		on_delete=models.SET_NULL,
		related_name="ledger_transactions",
		null=True,
		blank=True,
	)
	amount = models.DecimalField(max_digits=14, decimal_places=2)
	currency = models.CharField(max_length=3, default="KES")
	transaction_date = models.DateTimeField(default=timezone.now, db_index=True)
	status = models.CharField(max_length=30, choices=Status.choices, default=Status.DRAFT, db_index=True)
	created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="created_ledger_transactions")
	posted_at = models.DateTimeField(null=True, blank=True)
	reversed_at = models.DateTimeField(null=True, blank=True)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-transaction_date", "-created_at"]
		constraints = [
			models.UniqueConstraint(fields=["group", "reference"], name="uniq_ledger_transaction_reference_per_group"),
		]
		indexes = [
			models.Index(fields=["group"]),
			models.Index(fields=["member"]),
			models.Index(fields=["status"]),
			models.Index(fields=["created_at"]),
		]

	def __str__(self):
		return f"{self.reference} ({self.transaction_type})"

	def total_debits(self):
		total = self.entries.filter(entry_type=LedgerEntry.EntryType.DEBIT).aggregate(total=Sum("amount"))["total"]
		return total or Decimal("0.00")

	def total_credits(self):
		total = self.entries.filter(entry_type=LedgerEntry.EntryType.CREDIT).aggregate(total=Sum("amount"))["total"]
		return total or Decimal("0.00")

	def is_balanced(self):
		return self.total_debits() == self.total_credits()


class LedgerEntry(models.Model):
	class EntryType(models.TextChoices):
		DEBIT = "DEBIT", "Debit"
		CREDIT = "CREDIT", "Credit"

	id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
	transaction = models.ForeignKey(LedgerTransaction, on_delete=models.CASCADE, related_name="entries")
	account = models.ForeignKey(FinancialAccount, on_delete=models.PROTECT, related_name="ledger_entries")
	entry_type = models.CharField(max_length=10, choices=EntryType.choices, db_index=True)
	amount = models.DecimalField(max_digits=14, decimal_places=2)
	currency = models.CharField(max_length=3, default="KES")
	description = models.TextField(blank=True, null=True)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)

	class Meta:
		ordering = ["created_at"]
		indexes = [
			models.Index(fields=["transaction"]),
			models.Index(fields=["account"]),
			models.Index(fields=["entry_type"]),
		]

	def __str__(self):
		return f"{self.entry_type} {self.amount} on {self.transaction.reference}"


class Contribution(models.Model):
	class PaymentMethod(models.TextChoices):
		MPESA = "MPESA", "M-Pesa"
		CASH = "CASH", "Cash"
		BANK = "BANK", "Bank"
		MANUAL = "MANUAL", "Manual"
		OTHER = "OTHER", "Other"

	class Status(models.TextChoices):
		PENDING = "PENDING", "Pending"
		CONFIRMED = "CONFIRMED", "Confirmed"
		RECONCILED = "RECONCILED", "Reconciled"
		CANCELLED = "CANCELLED", "Cancelled"

	id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
	group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="contributions")
	member = models.ForeignKey(Member, on_delete=models.PROTECT, related_name="contributions")
	ledger_transaction = models.ForeignKey(
		LedgerTransaction,
		on_delete=models.SET_NULL,
		related_name="contribution_records",
		null=True,
		blank=True,
	)
	amount = models.DecimalField(max_digits=14, decimal_places=2)
	currency = models.CharField(max_length=3, default="KES")
	contribution_period = models.CharField(max_length=20, blank=True, null=True, db_index=True)
	payment_method = models.CharField(max_length=20, choices=PaymentMethod.choices, default=PaymentMethod.MPESA, db_index=True)
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING, db_index=True)
	received_at = models.DateTimeField(default=timezone.now, db_index=True)
	recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="recorded_contributions")
	notes = models.TextField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-received_at", "-created_at"]
		indexes = [
			models.Index(fields=["group"]),
			models.Index(fields=["member"]),
			models.Index(fields=["status"]),
		]

	def __str__(self):
		return f"Contribution {self.amount} from {self.member.full_name}"


class Withdrawal(models.Model):
	class Status(models.TextChoices):
		REQUESTED = "REQUESTED", "Requested"
		APPROVED = "APPROVED", "Approved"
		PAID = "PAID", "Paid"
		REJECTED = "REJECTED", "Rejected"
		CANCELLED = "CANCELLED", "Cancelled"

	id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
	group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="withdrawals")
	member = models.ForeignKey(Member, on_delete=models.SET_NULL, related_name="withdrawal_requests", null=True, blank=True)
	ledger_transaction = models.ForeignKey(
		LedgerTransaction,
		on_delete=models.SET_NULL,
		related_name="withdrawal_records",
		null=True,
		blank=True,
	)
	amount = models.DecimalField(max_digits=14, decimal_places=2)
	currency = models.CharField(max_length=3, default="KES")
	reason = models.TextField()
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.REQUESTED, db_index=True)
	requested_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="requested_withdrawals")
	approved_by = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.PROTECT,
		related_name="approved_withdrawals",
		null=True,
		blank=True,
	)
	paid_at = models.DateTimeField(null=True, blank=True)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-created_at"]
		indexes = [
			models.Index(fields=["group"]),
			models.Index(fields=["status"]),
			models.Index(fields=["created_at"]),
		]

	def __str__(self):
		return f"Withdrawal {self.amount} for {self.group.name}"


class Expense(models.Model):
	class PaymentMethod(models.TextChoices):
		MPESA = "MPESA", "M-Pesa"
		CASH = "CASH", "Cash"
		BANK = "BANK", "Bank"
		MANUAL = "MANUAL", "Manual"
		OTHER = "OTHER", "Other"

	class Status(models.TextChoices):
		PENDING = "PENDING", "Pending"
		APPROVED = "APPROVED", "Approved"
		PAID = "PAID", "Paid"
		CANCELLED = "CANCELLED", "Cancelled"

	id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
	group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="expenses")
	ledger_transaction = models.ForeignKey(
		LedgerTransaction,
		on_delete=models.SET_NULL,
		related_name="expense_records",
		null=True,
		blank=True,
	)
	title = models.CharField(max_length=255)
	description = models.TextField(blank=True)
	amount = models.DecimalField(max_digits=14, decimal_places=2)
	currency = models.CharField(max_length=3, default="KES")
	expense_date = models.DateTimeField(default=timezone.now, db_index=True)
	paid_to = models.CharField(max_length=255, blank=True, null=True)
	payment_method = models.CharField(max_length=20, choices=PaymentMethod.choices, default=PaymentMethod.MANUAL, db_index=True)
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING, db_index=True)
	recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="recorded_expenses")
	approved_by = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.PROTECT,
		related_name="approved_expenses",
		null=True,
		blank=True,
	)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-expense_date", "-created_at"]
		indexes = [
			models.Index(fields=["group"]),
			models.Index(fields=["status"]),
			models.Index(fields=["expense_date"]),
		]

	def __str__(self):
		return self.title


class Penalty(models.Model):
	class Status(models.TextChoices):
		UNPAID = "UNPAID", "Unpaid"
		PAID = "PAID", "Paid"
		WAIVED = "WAIVED", "Waived"
		CANCELLED = "CANCELLED", "Cancelled"

	id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
	group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="penalties")
	member = models.ForeignKey(Member, on_delete=models.PROTECT, related_name="penalties")
	ledger_transaction = models.ForeignKey(
		LedgerTransaction,
		on_delete=models.SET_NULL,
		related_name="penalty_records",
		null=True,
		blank=True,
	)
	reason = models.TextField()
	amount = models.DecimalField(max_digits=14, decimal_places=2)
	currency = models.CharField(max_length=3, default="KES")
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.UNPAID, db_index=True)
	issued_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="issued_penalties")
	issued_at = models.DateTimeField(default=timezone.now, db_index=True)
	paid_at = models.DateTimeField(null=True, blank=True)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-issued_at", "-created_at"]
		indexes = [
			models.Index(fields=["group"]),
			models.Index(fields=["member"]),
			models.Index(fields=["status"]),
		]

	def __str__(self):
		return f"Penalty {self.amount} for {self.member.full_name}"
