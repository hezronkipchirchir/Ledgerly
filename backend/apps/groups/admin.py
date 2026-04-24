from django.contrib import admin

from .models import Group


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
	list_display = ("name", "group_type", "status", "country", "created_at")
	list_filter = ("group_type", "status", "country")
	search_fields = ("name", "registration_number", "phone_number", "email")
	ordering = ("-created_at",)
