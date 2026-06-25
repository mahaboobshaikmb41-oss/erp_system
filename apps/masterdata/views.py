from apps.common.views import CRUDCreateView, CRUDDeleteView, CRUDListView, CRUDUpdateView

from . import forms, models

# ---------------------------------------------------------------------------
# Company
# ---------------------------------------------------------------------------

class CompanyListView(CRUDListView):
    model = models.Company
    permission_required = "masterdata.view_company"
    columns = [("Name", "name"), ("Tax ID", "tax_id"), ("Currency", "currency_code")]
    create_url_name = "masterdata:company-create"
    update_url_name = "masterdata:company-update"
    delete_url_name = "masterdata:company-delete"
    search_fields = ["name", "tax_id"]
    page_title = "Companies"


class CompanyCreateView(CRUDCreateView):
    model = models.Company
    form_class = forms.CompanyForm
    permission_required = "masterdata.add_company"
    success_url_name = "masterdata:company-list"


class CompanyUpdateView(CRUDUpdateView):
    model = models.Company
    form_class = forms.CompanyForm
    permission_required = "masterdata.change_company"
    success_url_name = "masterdata:company-list"


class CompanyDeleteView(CRUDDeleteView):
    model = models.Company
    permission_required = "masterdata.delete_company"
    success_url_name = "masterdata:company-list"


# ---------------------------------------------------------------------------
# Branch
# ---------------------------------------------------------------------------

class BranchListView(CRUDListView):
    model = models.Branch
    permission_required = "masterdata.view_branch"
    columns = [("Name", "name"), ("Company", "company.name"), ("Code", "code")]
    create_url_name = "masterdata:branch-create"
    update_url_name = "masterdata:branch-update"
    delete_url_name = "masterdata:branch-delete"
    search_fields = ["name", "code"]
    page_title = "Branches"


class BranchCreateView(CRUDCreateView):
    model = models.Branch
    form_class = forms.BranchForm
    permission_required = "masterdata.add_branch"
    success_url_name = "masterdata:branch-list"


class BranchUpdateView(CRUDUpdateView):
    model = models.Branch
    form_class = forms.BranchForm
    permission_required = "masterdata.change_branch"
    success_url_name = "masterdata:branch-list"


class BranchDeleteView(CRUDDeleteView):
    model = models.Branch
    permission_required = "masterdata.delete_branch"
    success_url_name = "masterdata:branch-list"


# ---------------------------------------------------------------------------
# Warehouse
# ---------------------------------------------------------------------------

class WarehouseListView(CRUDListView):
    model = models.Warehouse
    permission_required = "masterdata.view_warehouse"
    columns = [("Name", "name"), ("Branch", "branch.name"), ("Code", "code")]
    create_url_name = "masterdata:warehouse-create"
    update_url_name = "masterdata:warehouse-update"
    delete_url_name = "masterdata:warehouse-delete"
    search_fields = ["name", "code"]
    page_title = "Warehouses"


class WarehouseCreateView(CRUDCreateView):
    model = models.Warehouse
    form_class = forms.WarehouseForm
    permission_required = "masterdata.add_warehouse"
    success_url_name = "masterdata:warehouse-list"


class WarehouseUpdateView(CRUDUpdateView):
    model = models.Warehouse
    form_class = forms.WarehouseForm
    permission_required = "masterdata.change_warehouse"
    success_url_name = "masterdata:warehouse-list"


class WarehouseDeleteView(CRUDDeleteView):
    model = models.Warehouse
    permission_required = "masterdata.delete_warehouse"
    success_url_name = "masterdata:warehouse-list"


# ---------------------------------------------------------------------------
# Unit of Measure
# ---------------------------------------------------------------------------

class UnitOfMeasureListView(CRUDListView):
    model = models.UnitOfMeasure
    permission_required = "masterdata.view_unitofmeasure"
    columns = [("Name", "name"), ("Symbol", "symbol")]
    create_url_name = "masterdata:uom-create"
    update_url_name = "masterdata:uom-update"
    delete_url_name = "masterdata:uom-delete"
    search_fields = ["name", "symbol"]
    page_title = "Units of Measure"


class UnitOfMeasureCreateView(CRUDCreateView):
    model = models.UnitOfMeasure
    form_class = forms.UnitOfMeasureForm
    permission_required = "masterdata.add_unitofmeasure"
    success_url_name = "masterdata:uom-list"


class UnitOfMeasureUpdateView(CRUDUpdateView):
    model = models.UnitOfMeasure
    form_class = forms.UnitOfMeasureForm
    permission_required = "masterdata.change_unitofmeasure"
    success_url_name = "masterdata:uom-list"


class UnitOfMeasureDeleteView(CRUDDeleteView):
    model = models.UnitOfMeasure
    permission_required = "masterdata.delete_unitofmeasure"
    success_url_name = "masterdata:uom-list"


# ---------------------------------------------------------------------------
# Category
# ---------------------------------------------------------------------------

class CategoryListView(CRUDListView):
    model = models.Category
    permission_required = "masterdata.view_category"
    columns = [("Name", "name"), ("Parent", "parent.name")]
    create_url_name = "masterdata:category-create"
    update_url_name = "masterdata:category-update"
    delete_url_name = "masterdata:category-delete"
    search_fields = ["name"]
    page_title = "Categories"


class CategoryCreateView(CRUDCreateView):
    model = models.Category
    form_class = forms.CategoryForm
    permission_required = "masterdata.add_category"
    success_url_name = "masterdata:category-list"


class CategoryUpdateView(CRUDUpdateView):
    model = models.Category
    form_class = forms.CategoryForm
    permission_required = "masterdata.change_category"
    success_url_name = "masterdata:category-list"


class CategoryDeleteView(CRUDDeleteView):
    model = models.Category
    permission_required = "masterdata.delete_category"
    success_url_name = "masterdata:category-list"


# ---------------------------------------------------------------------------
# Tax Code
# ---------------------------------------------------------------------------

class TaxCodeListView(CRUDListView):
    model = models.TaxCode
    permission_required = "masterdata.view_taxcode"
    columns = [("Name", "name"), ("Rate %", "rate_percent")]
    create_url_name = "masterdata:taxcode-create"
    update_url_name = "masterdata:taxcode-update"
    delete_url_name = "masterdata:taxcode-delete"
    search_fields = ["name"]
    page_title = "Tax Codes"


class TaxCodeCreateView(CRUDCreateView):
    model = models.TaxCode
    form_class = forms.TaxCodeForm
    permission_required = "masterdata.add_taxcode"
    success_url_name = "masterdata:taxcode-list"


class TaxCodeUpdateView(CRUDUpdateView):
    model = models.TaxCode
    form_class = forms.TaxCodeForm
    permission_required = "masterdata.change_taxcode"
    success_url_name = "masterdata:taxcode-list"


class TaxCodeDeleteView(CRUDDeleteView):
    model = models.TaxCode
    permission_required = "masterdata.delete_taxcode"
    success_url_name = "masterdata:taxcode-list"


# ---------------------------------------------------------------------------
# Product
# ---------------------------------------------------------------------------

class ProductListView(CRUDListView):
    model = models.Product
    permission_required = "masterdata.view_product"
    columns = [
        ("SKU", "sku"), ("Name", "name"), ("Category", "category.name"),
        ("UOM", "uom.symbol"), ("Cost", "cost_price"), ("Sale Price", "sale_price"),
    ]
    create_url_name = "masterdata:product-create"
    update_url_name = "masterdata:product-update"
    delete_url_name = "masterdata:product-delete"
    search_fields = ["sku", "name"]
    page_title = "Products"


class ProductCreateView(CRUDCreateView):
    model = models.Product
    form_class = forms.ProductForm
    permission_required = "masterdata.add_product"
    success_url_name = "masterdata:product-list"


class ProductUpdateView(CRUDUpdateView):
    model = models.Product
    form_class = forms.ProductForm
    permission_required = "masterdata.change_product"
    success_url_name = "masterdata:product-list"


class ProductDeleteView(CRUDDeleteView):
    model = models.Product
    permission_required = "masterdata.delete_product"
    success_url_name = "masterdata:product-list"


# ---------------------------------------------------------------------------
# Customer
# ---------------------------------------------------------------------------

class CustomerListView(CRUDListView):
    model = models.Customer
    permission_required = "masterdata.view_customer"
    columns = [("Code", "code"), ("Name", "name"), ("Phone", "phone"), ("Credit Limit", "credit_limit")]
    create_url_name = "masterdata:customer-create"
    update_url_name = "masterdata:customer-update"
    delete_url_name = "masterdata:customer-delete"
    search_fields = ["code", "name"]
    page_title = "Customers"


class CustomerCreateView(CRUDCreateView):
    model = models.Customer
    form_class = forms.CustomerForm
    permission_required = "masterdata.add_customer"
    success_url_name = "masterdata:customer-list"


class CustomerUpdateView(CRUDUpdateView):
    model = models.Customer
    form_class = forms.CustomerForm
    permission_required = "masterdata.change_customer"
    success_url_name = "masterdata:customer-list"


class CustomerDeleteView(CRUDDeleteView):
    model = models.Customer
    permission_required = "masterdata.delete_customer"
    success_url_name = "masterdata:customer-list"


# ---------------------------------------------------------------------------
# Supplier
# ---------------------------------------------------------------------------

class SupplierListView(CRUDListView):
    model = models.Supplier
    permission_required = "masterdata.view_supplier"
    columns = [("Code", "code"), ("Name", "name"), ("Phone", "phone")]
    create_url_name = "masterdata:supplier-create"
    update_url_name = "masterdata:supplier-update"
    delete_url_name = "masterdata:supplier-delete"
    search_fields = ["code", "name"]
    page_title = "Suppliers"


class SupplierCreateView(CRUDCreateView):
    model = models.Supplier
    form_class = forms.SupplierForm
    permission_required = "masterdata.add_supplier"
    success_url_name = "masterdata:supplier-list"


class SupplierUpdateView(CRUDUpdateView):
    model = models.Supplier
    form_class = forms.SupplierForm
    permission_required = "masterdata.change_supplier"
    success_url_name = "masterdata:supplier-list"


class SupplierDeleteView(CRUDDeleteView):
    model = models.Supplier
    permission_required = "masterdata.delete_supplier"
    success_url_name = "masterdata:supplier-list"
