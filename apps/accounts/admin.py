from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Role, User


@admin.register(User)
class ERPUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("ERP Details", {"fields": ("employee_code", "phone")}),
    )
    list_display = ["username", "email", "first_name", "last_name", "employee_code", "is_active", "is_staff"]
    search_fields = ["username", "email", "employee_code", "first_name", "last_name"]


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ["group", "description", "is_system_role"]
    autocomplete_fields = ["group"]
