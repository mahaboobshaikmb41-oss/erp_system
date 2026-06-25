from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models, transaction

from apps.common.models import AuditModel


class Company(AuditModel):
    name = models.CharField(max_length=200)
    legal_name = models.CharField(max_length=200, blank=True)
    tax_id = models.CharField(max_length=30, blank=True, help_text="GSTIN / VAT / Tax registration number")
    address = models.TextField(blank=True)
    currency_code = models.CharField(max_length=3, default="INR")
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)

    class Meta:
        verbose_name_plural = "companies"

    def __str__(self):
        return self.name


class Branch(AuditModel):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="branches")
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20)
    address = models.TextField(blank=True)
    is_head_office = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["company", "code"], name="uq_branch_company_code"),
        ]
        verbose_name_plural = "branches"

    def __str__(self):
        return f"{self.name} ({self.company.name})"


class Warehouse(AuditModel):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name="warehouses")
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["branch", "code"], name="uq_warehouse_branch_code"),
        ]

    def __str__(self):
        return f"{self.name} ({self.branch.name})"


class UnitOfMeasure(AuditModel):
    name = models.CharField(max_length=50, unique=True)
    symbol = models.CharField(max_length=10, unique=True)

    class Meta:
        verbose_name = "Unit of Measure"
        verbose_name_plural = "Units of Measure"

    def __str__(self):
        return self.symbol


class Category(AuditModel):
    name = models.CharField(max_length=150)
    parent = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.SET_NULL, related_name="children"
    )

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class TaxCode(AuditModel):
    name = models.CharField(max_length=50)
    rate_percent = models.DecimalField(
        max_digits=5, decimal_places=2, validators=[MinValueValidator(0), MaxValueValidator(100)]
    )

    class Meta:
        verbose_name = "Tax Code"

    def __str__(self):
        return f"{self.name} ({self.rate_percent}%)"


class Product(AuditModel):
    sku = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    uom = models.ForeignKey(UnitOfMeasure, on_delete=models.PROTECT, related_name="products")
    tax_code = models.ForeignKey(TaxCode, on_delete=models.PROTECT, related_name="products", null=True, blank=True)
    cost_price = models.DecimalField(max_digits=14, decimal_places=2, validators=[MinValueValidator(0)])
    sale_price = models.DecimalField(max_digits=14, decimal_places=2, validators=[MinValueValidator(0)])
    reorder_level = models.DecimalField(max_digits=14, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.sku} - {self.name}"


class Customer(AuditModel):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=200)
    tax_id = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    billing_address = models.TextField(blank=True)
    shipping_address = models.TextField(blank=True)
    credit_limit = models.DecimalField(max_digits=14, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    payment_terms_days = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.code} - {self.name}"


class Supplier(AuditModel):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=200)
    tax_id = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    payment_terms_days = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.code} - {self.name}"


class DocumentSequence(models.Model):
    """
    Generates gap-aware, atomic document numbers per (company, doc_type, year),
    e.g. SO-2026-000123. Never derive document numbers from len(queryset) —
    that breaks under concurrent requests and after deletions.
    """

    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="sequences")
    doc_type = models.CharField(max_length=30)
    prefix = models.CharField(max_length=10)
    year = models.PositiveIntegerField()
    last_number = models.PositiveIntegerField(default=0)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["company", "doc_type", "year"], name="uq_doc_sequence_company_type_year"
            )
        ]

    def __str__(self):
        return f"{self.prefix}-{self.year}-{self.doc_type}"

    @classmethod
    def next_number(cls, company, doc_type, prefix, year):
        """
        Must be called from inside an outer transaction.atomic() block by the
        caller (e.g. SalesOrder.save()), so the row lock is held for the
        full duration of the parent document's creation, not just this step.
        """
        with transaction.atomic():
            seq, _ = cls.objects.select_for_update().get_or_create(
                company=company,
                doc_type=doc_type,
                year=year,
                defaults={"prefix": prefix, "last_number": 0},
            )
            seq.last_number += 1
            seq.save(update_fields=["last_number"])
            return f"{seq.prefix}-{seq.year}-{seq.last_number:06d}"
