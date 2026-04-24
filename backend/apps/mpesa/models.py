import uuid

from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.groups.models import Group
from apps.ledger.models import Contribution, LedgerTransaction
from apps.members.models import Member


class MpesaTransaction(models.Model):
	class Status(models.TextChoices):
		RECEIVED = "RECEIVED", "Received"
		MATCHED = "MATCHED", "Matched"
		RECONCILED = "RECONCILED", "Reconciled"
		DUPLICATE = "DUPLICATE", "Duplicate"
		FAILED = "FAILED", "Failed"
		IGNORED = "IGNORED", "Ignored"

	id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
	group = models.ForeignKey(Group, on_delete=models.SET_NULL, related_name="mpesa_transactions", null=True, blank=True)
	member = models.ForeignKey(Member, on_delete=models.SET_NULL, related_name="mpesa_transactions", null=True, blank=True)
	transaction_code = models.CharField(max_length=100, unique=True, db_index=True)
	phone_number = models.CharField(max_length=20, db_index=True)
	amount = models.DecimalField(max_digits=14, decimal_places=2)
	currency = models.CharField(max_length=3, default="KES")
	transaction_date = models.DateTimeField(default=timezone.now, db_index=True)
	sender_name = models.CharField(max_length=255, blank=True, null=True)
	account_reference = models.CharField(max_length=255, blank=True, null=True)
	transaction_description = models.TextField(blank=True, null=True)
	raw_payload = models.JSONField(default=dict, blank=True)
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.RECEIVED, db_index=True)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-transaction_date", "-created_at"]
		indexes = [
			models.Index(fields=["group"]),
			models.Index(fields=["member"]),
			models.Index(fields=["status"]),
		]

	def __str__(self):
		return self.transaction_code


class MpesaReconciliation(models.Model):
	class MatchStatus(models.TextChoices):
		UNMATCHED = "UNMATCHED", "Unmatched"
		AUTO_MATCHED = "AUTO_MATCHED", "Auto Matched"
		MANUALLY_MATCHED = "MANUALLY_MATCHED", "Manually Matched"
		CONFLICT = "CONFLICT", "Conflict"
		CONFIRMED = "CONFIRMED", "Confirmed"

	id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
	mpesa_transaction = models.ForeignKey(MpesaTransaction, on_delete=models.CASCADE, related_name="reconciliations")
	ledger_transaction = models.ForeignKey(
		LedgerTransaction,
		on_delete=models.SET_NULL,
		related_name="mpesa_reconciliations",
		null=True,
		blank=True,
	)
	contribution = models.ForeignKey(
		Contribution,
		on_delete=models.SET_NULL,
		related_name="mpesa_reconciliations",
		null=True,
		blank=True,
	)
	matched_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, related_name="mpesa_matches", null=True, blank=True)
	match_status = models.CharField(max_length=30, choices=MatchStatus.choices, default=MatchStatus.UNMATCHED, db_index=True)
	confidence_score = models.DecimalField(max_digits=5, decimal_places=2, default=0)
	notes = models.TextField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-created_at"]
		indexes = [
			models.Index(fields=["match_status"]),
			models.Index(fields=["created_at"]),
		]

	def __str__(self):
		return f"Reconciliation {self.mpesa_transaction.transaction_code}"
