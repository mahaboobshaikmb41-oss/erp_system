from decimal import Decimal

from django.core.exceptions import ValidationError
from django.test import TestCase

from apps.masterdata.models import Category, Company, DocumentSequence, Product, TaxCode, UnitOfMeasure


class CompanyModelTests(TestCase):
    def test_str_returns_name(self):
        company = Company.objects.create(name="Acme Corp")
        self.assertEqual(str(company), "Acme Corp")


class ProductModelTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Electronics")
        self.uom = UnitOfMeasure.objects.create(name="Piece", symbol="PCS")

    def test_str_includes_sku_and_name(self):
        product = Product.objects.create(
            sku="SKU-001", name="Widget", category=self.category, uom=self.uom,
            cost_price=Decimal("10.00"), sale_price=Decimal("15.00"),
        )
        self.assertEqual(str(product), "SKU-001 - Widget")

    def test_negative_cost_price_fails_validation(self):
        product = Product(
            sku="SKU-002", name="Bad Widget", category=self.category, uom=self.uom,
            cost_price=Decimal("-5.00"), sale_price=Decimal("15.00"),
        )
        with self.assertRaises(ValidationError):
            product.full_clean()


class TaxCodeModelTests(TestCase):
    def test_rate_over_100_fails_validation(self):
        tax_code = TaxCode(name="Invalid", rate_percent=Decimal("150.00"))
        with self.assertRaises(ValidationError):
            tax_code.full_clean()


class DocumentSequenceTests(TestCase):
    def setUp(self):
        self.company = Company.objects.create(name="Acme Corp")

    def test_next_number_increments_sequentially(self):
        first = DocumentSequence.next_number(self.company, "SO", "SO", 2026)
        second = DocumentSequence.next_number(self.company, "SO", "SO", 2026)
        self.assertEqual(first, "SO-2026-000001")
        self.assertEqual(second, "SO-2026-000002")

    def test_different_doc_types_have_independent_counters(self):
        so_number = DocumentSequence.next_number(self.company, "SO", "SO", 2026)
        po_number = DocumentSequence.next_number(self.company, "PO", "PO", 2026)
        self.assertEqual(so_number, "SO-2026-000001")
        self.assertEqual(po_number, "PO-2026-000001")
