import uuid

from django.db import models

from apps.groups.models import Group
from apps.ledger.models import LedgerTransaction
from apps.mpesa.models import MpesaTransaction


class AnomalyFlag(models.Model):
	class FlagType(models.TextChoices):
		DUPLICATE_PAYMENT = "DUPLICATE_PAYMENT", "Duplicate Payment"
		UNUSUAL_AMOUNT = "UNUSUAL_AMOUNT", "Unusual Amount"
		UNMATCHED_PAYMENT = "UNMATCHED_PAYMENT", "Unmatched Payment"
		FREQUENT_REVERSAL = "FREQUENT_REVERSAL", "Frequent Reversal"
		MANUAL_ADJUSTMENT = "MANUAL_ADJUSTMENT", "Manual Adjustment"
		OTHER = "OTHER", "Other"

	class Severity(models.TextChoices):
		LOW = "LOW", "Low"
		MEDIUM = "MEDIUM", "Medium"
		HIGH = "HIGH", "High"
		CRITICAL = "CRITICAL", "Critical"

	class Status(models.TextChoices):
		OPEN = "OPEN", "Open"
		REVIEWING = "REVIEWING", "Reviewing"
		RESOLVED = "RESOLVED", "Resolved"
		DISMISSED = "DISMISSED", "Dismissed"

	id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
	group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="anomaly_flags")
	ledger_transaction = models.ForeignKey(
		LedgerTransaction,
		on_delete=models.SET_NULL,
		related_name="anomaly_flags",
		null=True,
		blank=True,
	)
	mpesa_transaction = models.ForeignKey(
		MpesaTransaction,
		on_delete=models.SET_NULL,
		related_name="anomaly_flags",
		null=True,
		blank=True,
	)
	flag_type = models.CharField(max_length=30, choices=FlagType.choices, db_index=True)
	severity = models.CharField(max_length=20, choices=Severity.choices, db_index=True)
	description = models.TextField()
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.OPEN, db_index=True)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)
	updated_at = models.DateTimeField(auto_now=True)
	resolved_at = models.DateTimeField(null=True, blank=True)

	class Meta:
		ordering = ["-created_at"]
		indexes = [
			models.Index(fields=["group"]),
			models.Index(fields=["status"]),
			models.Index(fields=["flag_type"]),
		]

	def __str__(self):
		return f"{self.flag_type} ({self.severity})"
