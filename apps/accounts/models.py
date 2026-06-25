from django.contrib.auth.models import AbstractUser, Group
from django.db import models


class User(AbstractUser):
    """
    Custom user so we can attach ERP-specific fields without a fragile
    OneToOne profile table.
    """

    employee_code = models.CharField(max_length=20, blank=True, unique=False)
    phone = models.CharField(max_length=20, blank=True)
    branch = models.ForeignKey(
        "masterdata.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="users"
    )

    class Meta:
        db_table = "accounts_user"

    def __str__(self):
        return self.get_full_name() or self.username


class Role(models.Model):
    """
    Thin metadata wrapper around Django's Group. Group is the actual
    permission-carrying object (so admin's built-in group permission UI
    keeps working); Role just adds a human description and module tag
    for the ERP's own role-management screens.
    """

    group = models.OneToOneField(Group, on_delete=models.CASCADE, related_name="role")
    description = models.CharField(max_length=255, blank=True)
    is_system_role = models.BooleanField(
        default=False, help_text="System roles (Admin, Sales, etc.) cannot be deleted from the UI."
    )

    class Meta:
        db_table = "accounts_role"

    def __str__(self):
        return self.group.name
