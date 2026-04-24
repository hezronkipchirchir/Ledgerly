import uuid

from django.conf import settings
from django.db import models

from apps.groups.models import Group
from apps.members.models import Member


class Notification(models.Model):
	class NotificationType(models.TextChoices):
		CONTRIBUTION_RECEIVED = "CONTRIBUTION_RECEIVED", "Contribution Received"
		PAYMENT_RECONCILED = "PAYMENT_RECONCILED", "Payment Reconciled"
		PENALTY_ISSUED = "PENALTY_ISSUED", "Penalty Issued"
		WITHDRAWAL_APPROVED = "WITHDRAWAL_APPROVED", "Withdrawal Approved"
		EXPENSE_RECORDED = "EXPENSE_RECORDED", "Expense Recorded"
		SECURITY_ALERT = "SECURITY_ALERT", "Security Alert"
		SYSTEM_ALERT = "SYSTEM_ALERT", "System Alert"

	class Channel(models.TextChoices):
		TELEGRAM = "TELEGRAM", "Telegram"
		SMS = "SMS", "SMS"
		EMAIL = "EMAIL", "Email"
		IN_APP = "IN_APP", "In App"

	class Status(models.TextChoices):
		PENDING = "PENDING", "Pending"
		SENT = "SENT", "Sent"
		FAILED = "FAILED", "Failed"
		CANCELLED = "CANCELLED", "Cancelled"

	id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
	group = models.ForeignKey(Group, on_delete=models.SET_NULL, related_name="notifications", null=True, blank=True)
	member = models.ForeignKey(Member, on_delete=models.SET_NULL, related_name="notifications", null=True, blank=True)
	user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, related_name="notifications", null=True, blank=True)
	notification_type = models.CharField(max_length=40, choices=NotificationType.choices, db_index=True)
	channel = models.CharField(max_length=20, choices=Channel.choices, db_index=True)
	title = models.CharField(max_length=255)
	message = models.TextField()
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING, db_index=True)
	sent_at = models.DateTimeField(null=True, blank=True)
	metadata = models.JSONField(default=dict, blank=True)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-created_at"]
		indexes = [
			models.Index(fields=["group"]),
			models.Index(fields=["status"]),
			models.Index(fields=["notification_type"]),
		]

	def __str__(self):
		return f"{self.notification_type} - {self.title}"
