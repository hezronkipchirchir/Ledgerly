import uuid

from django.conf import settings
from django.db import models

from apps.groups.models import Group


class AuditLog(models.Model):
	class Action(models.TextChoices):
		CREATE = "CREATE", "Create"
		UPDATE = "UPDATE", "Update"
		DELETE = "DELETE", "Delete"
		LOGIN = "LOGIN", "Login"
		LOGOUT = "LOGOUT", "Logout"
		POST_TRANSACTION = "POST_TRANSACTION", "Post Transaction"
		REVERSE_TRANSACTION = "REVERSE_TRANSACTION", "Reverse Transaction"
		RECONCILE_MPESA = "RECONCILE_MPESA", "Reconcile M-Pesa"
		EXPORT_REPORT = "EXPORT_REPORT", "Export Report"
		CHANGE_SETTINGS = "CHANGE_SETTINGS", "Change Settings"

	id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
	actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, related_name="audit_logs", null=True, blank=True)
	group = models.ForeignKey(Group, on_delete=models.SET_NULL, related_name="audit_logs", null=True, blank=True)
	action = models.CharField(max_length=40, choices=Action.choices, db_index=True)
	entity_type = models.CharField(max_length=100, db_index=True)
	entity_id = models.CharField(max_length=100, db_index=True)
	description = models.TextField(blank=True)
	ip_address = models.GenericIPAddressField(null=True, blank=True)
	user_agent = models.TextField(blank=True, null=True)
	metadata = models.JSONField(default=dict, blank=True)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)

	class Meta:
		ordering = ["-created_at"]
		indexes = [
			models.Index(fields=["action"]),
			models.Index(fields=["entity_type"]),
			models.Index(fields=["created_at"]),
		]

	def __str__(self):
		return f"{self.action} {self.entity_type}:{self.entity_id}"
