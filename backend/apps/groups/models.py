import uuid

from django.conf import settings
from django.db import models


class Group(models.Model):
	class GroupType(models.TextChoices):
		CHAMA = "CHAMA", "Chama"
		SACCO = "SACCO", "SACCO"
		COMMUNITY_SAVINGS = "COMMUNITY_SAVINGS", "Community Savings"
		TABLE_BANKING = "TABLE_BANKING", "Table Banking"
		WELFARE_GROUP = "WELFARE_GROUP", "Welfare Group"
		OTHER = "OTHER", "Other"

	class Status(models.TextChoices):
		ACTIVE = "ACTIVE", "Active"
		INACTIVE = "INACTIVE", "Inactive"
		SUSPENDED = "SUSPENDED", "Suspended"
		ARCHIVED = "ARCHIVED", "Archived"

	id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
	name = models.CharField(max_length=255, db_index=True)
	description = models.TextField(blank=True)
	registration_number = models.CharField(max_length=100, blank=True, null=True, db_index=True)
	group_type = models.CharField(max_length=30, choices=GroupType.choices, default=GroupType.CHAMA, db_index=True)
	phone_number = models.CharField(max_length=20, blank=True, null=True, db_index=True)
	email = models.EmailField(blank=True, null=True, db_index=True)
	county = models.CharField(max_length=100, blank=True, null=True, db_index=True)
	country = models.CharField(max_length=100, default="Kenya")
	currency = models.CharField(max_length=3, default="KES")
	created_by = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.PROTECT,
		related_name="created_groups",
	)
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE, db_index=True)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-created_at"]
		indexes = [
			models.Index(fields=["status"]),
			models.Index(fields=["group_type"]),
			models.Index(fields=["created_at"]),
		]

	def __str__(self):
		return self.name
