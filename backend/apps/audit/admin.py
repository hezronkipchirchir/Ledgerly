from django.contrib import admin

from .models import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
	list_display = ("action", "entity_type", "entity_id", "actor", "group", "created_at")
	list_filter = ("action", "group")
	search_fields = ("entity_type", "entity_id", "description")
