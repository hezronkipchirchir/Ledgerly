import uuid

from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.groups.models import Group


class Member(models.Model):
	class Role(models.TextChoices):
		CHAIRPERSON = "CHAIRPERSON", "Chairperson"
		TREASURER = "TREASURER", "Treasurer"
		SECRETARY = "SECRETARY", "Secretary"
		MEMBER = "MEMBER", "Member"
		VIEWER = "VIEWER", "Viewer"

	class Status(models.TextChoices):
		ACTIVE = "ACTIVE", "Active"
		INACTIVE = "INACTIVE", "Inactive"
		SUSPENDED = "SUSPENDED", "Suspended"
		EXITED = "EXITED", "Exited"

	id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
	group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="members")
	user = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.SET_NULL,
		related_name="group_memberships",
		null=True,
		blank=True,
	)
	full_name = models.CharField(max_length=255, db_index=True)
	phone_number = models.CharField(max_length=20, db_index=True)
	national_id = models.CharField(max_length=50, blank=True, null=True, db_index=True)
	email = models.EmailField(blank=True, null=True, db_index=True)
	role = models.CharField(max_length=20, choices=Role.choices, default=Role.MEMBER, db_index=True)
	membership_number = models.CharField(max_length=50, blank=True, null=True, db_index=True)
	joined_at = models.DateTimeField(default=timezone.now, db_index=True)
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE, db_index=True)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-created_at"]
		constraints = [
			models.UniqueConstraint(fields=["group", "phone_number"], name="uniq_member_phone_per_group"),
			models.UniqueConstraint(
				fields=["group", "membership_number"],
				condition=models.Q(membership_number__isnull=False) & ~models.Q(membership_number=""),
				name="uniq_member_membership_number_per_group",
			),
		]
		indexes = [
			models.Index(fields=["group"]),
			models.Index(fields=["phone_number"]),
			models.Index(fields=["status"]),
			models.Index(fields=["joined_at"]),
		]

	def __str__(self):
		return f"{self.full_name} ({self.group.name})"
