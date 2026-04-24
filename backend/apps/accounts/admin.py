from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
	model = User
	list_display = ("username", "phone_number", "role", "is_verified", "is_staff", "is_superuser")
	list_filter = ("role", "is_verified", "is_staff", "is_superuser")
	search_fields = ("username", "first_name", "last_name", "email", "phone_number")
	ordering = ("username",)
	readonly_fields = ("created_at", "updated_at")

	fieldsets = BaseUserAdmin.fieldsets + (
		(
			"Ledgerly profile",
			{"fields": ("phone_number", "role", "is_verified", "created_at", "updated_at")},
		),
	)
	add_fieldsets = BaseUserAdmin.add_fieldsets + (
		(
			"Ledgerly profile",
			{"fields": ("phone_number", "role", "is_verified")},
		),
	)
