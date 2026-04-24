from django.contrib import admin

from .models import Member


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
	list_display = ("full_name", "group", "role", "status", "phone_number", "joined_at")
	list_filter = ("group", "role", "status")
	search_fields = ("full_name", "phone_number", "membership_number", "email")
	ordering = ("-created_at",)
