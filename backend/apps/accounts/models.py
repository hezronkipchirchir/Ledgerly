import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
	class Role(models.TextChoices):
		SUPER_ADMIN = "SUPER_ADMIN", "Super Admin"
		GROUP_ADMIN = "GROUP_ADMIN", "Group Admin"
		TREASURER = "TREASURER", "Treasurer"
		MEMBER = "MEMBER", "Member"
		VIEWER = "VIEWER", "Viewer"

	id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
	phone_number = models.CharField(max_length=20, unique=True, null=True, blank=True, db_index=True)
	role = models.CharField(max_length=20, choices=Role.choices, default=Role.MEMBER, db_index=True)
	is_verified = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True, db_index=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["username"]
		indexes = [
			models.Index(fields=["phone_number"]),
			models.Index(fields=["role"]),
			models.Index(fields=["created_at"]),
		]

	def __str__(self):
		return self.get_username() or self.phone_number or str(self.id)
