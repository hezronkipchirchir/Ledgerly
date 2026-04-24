from django.contrib import admin

from .models import AnomalyFlag


@admin.register(AnomalyFlag)
class AnomalyFlagAdmin(admin.ModelAdmin):
	list_display = ("flag_type", "severity", "status", "group", "created_at")
	list_filter = ("flag_type", "severity", "status")
	search_fields = ("description",)
