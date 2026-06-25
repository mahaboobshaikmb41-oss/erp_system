from django import forms

from .models import Branch, Category, Company, Customer, Product, Supplier, TaxCode, UnitOfMeasure, Warehouse

BOOTSTRAP_TEXT = {"class": "form-control"}
BOOTSTRAP_SELECT = {"class": "form-select"}
BOOTSTRAP_CHECK = {"class": "form-check-input"}


def _widgets_for(model_fields, text_fields=(), textarea_fields=(), select_fields=(), check_fields=()):
    widgets = {}
    for field in text_fields:
        widgets[field] = forms.TextInput(attrs=BOOTSTRAP_TEXT)
    for field in textarea_fields:
        widgets[field] = forms.Textarea(attrs={**BOOTSTRAP_TEXT, "rows": 3})
    for field in select_fields:
        widgets[field] = forms.Select(attrs=BOOTSTRAP_SELECT)
    for field in check_fields:
        widgets[field] = forms.CheckboxInput(attrs=BOOTSTRAP_CHECK)
    return widgets


class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ["name", "legal_name", "tax_id", "address", "currency_code", "phone", "email"]
        widgets = _widgets_for(fields, text_fields=["name", "legal_name", "tax_id", "currency_code", "phone", "email"], textarea_fields=["address"])


class BranchForm(forms.ModelForm):
    class Meta:
        model = Branch
        fields = ["company", "name", "code", "address", "is_head_office"]
        widgets = _widgets_for(
            fields,
            text_fields=["name", "code"],
            textarea_fields=["address"],
            select_fields=["company"],
            check_fields=["is_head_office"],
        )


class WarehouseForm(forms.ModelForm):
    class Meta:
        model = Warehouse
        fields = ["branch", "name", "code"]
        widgets = _widgets_for(fields, text_fields=["name", "code"], select_fields=["branch"])


class UnitOfMeasureForm(forms.ModelForm):
    class Meta:
        model = UnitOfMeasure
        fields = ["name", "symbol"]
        widgets = _widgets_for(fields, text_fields=["name", "symbol"])


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name", "parent"]
        widgets = _widgets_for(fields, text_fields=["name"], select_fields=["parent"])


class TaxCodeForm(forms.ModelForm):
    class Meta:
        model = TaxCode
        fields = ["name", "rate_percent"]
        widgets = _widgets_for(fields, text_fields=["name", "rate_percent"])


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "sku", "name", "category", "uom", "tax_code",
            "cost_price", "sale_price", "reorder_level", "description",
        ]
        widgets = _widgets_for(
            fields,
            text_fields=["sku", "name", "cost_price", "sale_price", "reorder_level"],
            textarea_fields=["description"],
            select_fields=["category", "uom", "tax_code"],
        )

    def clean(self):
        cleaned_data = super().clean()
        cost_price = cleaned_data.get("cost_price")
        sale_price = cleaned_data.get("sale_price")
        if cost_price is not None and sale_price is not None and sale_price < cost_price:
            self.add_error("sale_price", "Sale price cannot be lower than cost price.")
        return cleaned_data


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = [
            "code", "name", "tax_id", "email", "phone",
            "billing_address", "shipping_address", "credit_limit", "payment_terms_days",
        ]
        widgets = _widgets_for(
            fields,
            text_fields=["code", "name", "tax_id", "email", "phone", "credit_limit", "payment_terms_days"],
            textarea_fields=["billing_address", "shipping_address"],
        )


class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = ["code", "name", "tax_id", "email", "phone", "address", "payment_terms_days"]
        widgets = _widgets_for(
            fields,
            text_fields=["code", "name", "tax_id", "email", "phone", "payment_terms_days"],
            textarea_fields=["address"],
        )
