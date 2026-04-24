from django.contrib import admin

from .models import MpesaReconciliation, MpesaTransaction


@admin.register(MpesaTransaction)
class MpesaTransactionAdmin(admin.ModelAdmin):
	list_display = ("transaction_code", "phone_number", "amount", "status", "transaction_date")
	list_filter = ("status",)
	search_fields = ("transaction_code", "phone_number", "account_reference", "sender_name")


@admin.register(MpesaReconciliation)
class MpesaReconciliationAdmin(admin.ModelAdmin):
	list_display = ("mpesa_transaction", "match_status", "confidence_score", "matched_by", "created_at")
	list_filter = ("match_status",)
	search_fields = ("mpesa_transaction__transaction_code", "notes")
