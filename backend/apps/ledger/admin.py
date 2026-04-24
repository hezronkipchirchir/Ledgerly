from django.contrib import admin

from .models import Contribution, Expense, FinancialAccount, LedgerEntry, LedgerTransaction, Penalty, Withdrawal


@admin.register(FinancialAccount)
class FinancialAccountAdmin(admin.ModelAdmin):
	list_display = ("code", "name", "group", "account_type", "status")
	list_filter = ("account_type", "status", "group")
	search_fields = ("code", "name", "description")


@admin.register(LedgerTransaction)
class LedgerTransactionAdmin(admin.ModelAdmin):
	list_display = ("reference", "group", "transaction_type", "amount", "status", "transaction_date")
	list_filter = ("transaction_type", "status", "group")
	search_fields = ("reference", "description")


@admin.register(LedgerEntry)
class LedgerEntryAdmin(admin.ModelAdmin):
	list_display = ("transaction", "account", "entry_type", "amount", "currency")
	list_filter = ("entry_type", "currency")
	search_fields = ("transaction__reference", "account__code", "account__name")


@admin.register(Contribution)
class ContributionAdmin(admin.ModelAdmin):
	list_display = ("member", "group", "amount", "payment_method", "status", "received_at")
	list_filter = ("payment_method", "status", "group")
	search_fields = ("member__full_name", "notes", "contribution_period")


@admin.register(Withdrawal)
class WithdrawalAdmin(admin.ModelAdmin):
	list_display = ("group", "member", "amount", "status", "created_at")
	list_filter = ("status", "group")
	search_fields = ("reason",)


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
	list_display = ("title", "group", "amount", "status", "expense_date")
	list_filter = ("status", "payment_method", "group")
	search_fields = ("title", "description", "paid_to")


@admin.register(Penalty)
class PenaltyAdmin(admin.ModelAdmin):
	list_display = ("member", "group", "amount", "status", "issued_at")
	list_filter = ("status", "group")
	search_fields = ("reason", "member__full_name")
