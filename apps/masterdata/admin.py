from django.contrib import admin

from . import models


@admin.register(models.Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ["name", "tax_id", "currency_code", "is_active"]
    search_fields = ["name", "tax_id"]


@admin.register(models.Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ["name", "company", "code", "is_head_office", "is_active"]
    list_filter = ["company"]
    search_fields = ["name", "code"]


@admin.register(models.Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ["name", "branch", "code", "is_active"]
    list_filter = ["branch"]
    search_fields = ["name", "code"]


@admin.register(models.UnitOfMeasure)
class UnitOfMeasureAdmin(admin.ModelAdmin):
    list_display = ["name", "symbol"]
    search_fields = ["name", "symbol"]


@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "parent"]
    list_filter = ["parent"]
    search_fields = ["name"]


@admin.register(models.TaxCode)
class TaxCodeAdmin(admin.ModelAdmin):
    list_display = ["name", "rate_percent"]
    search_fields = ["name"]


@admin.register(models.Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["sku", "name", "category", "uom", "cost_price", "sale_price", "reorder_level", "is_active"]
    list_filter = ["category", "uom", "tax_code"]
    search_fields = ["sku", "name"]


@admin.register(models.Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ["code", "name", "phone", "credit_limit", "payment_terms_days", "is_active"]
    search_fields = ["code", "name", "tax_id"]


@admin.register(models.Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ["code", "name", "phone", "payment_terms_days", "is_active"]
    search_fields = ["code", "name", "tax_id"]


@admin.register(models.DocumentSequence)
class DocumentSequenceAdmin(admin.ModelAdmin):
    list_display = ["company", "doc_type", "year", "prefix", "last_number"]
    list_filter = ["company", "doc_type", "year"]
