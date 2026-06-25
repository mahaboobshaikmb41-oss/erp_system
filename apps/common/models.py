from django.conf import settings
from django.db import models


class AuditModel(models.Model):
    """
    Abstract base for every business model in the ERP. Gives consistent
    created/updated tracking and a soft-disable flag instead of hard deletes,
    which financial/inventory records must never lose.
    """

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="+",
        on_delete=models.SET_NULL,
    )
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        related_name="+",
        on_delete=models.SET_NULL,
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True
