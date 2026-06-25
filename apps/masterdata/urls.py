from django.urls import path

from . import views

app_name = "masterdata"

urlpatterns = [
    # Company
    path("companies/", views.CompanyListView.as_view(), name="company-list"),
    path("companies/new/", views.CompanyCreateView.as_view(), name="company-create"),
    path("companies/<int:pk>/edit/", views.CompanyUpdateView.as_view(), name="company-update"),
    path("companies/<int:pk>/delete/", views.CompanyDeleteView.as_view(), name="company-delete"),
    # Branch
    path("branches/", views.BranchListView.as_view(), name="branch-list"),
    path("branches/new/", views.BranchCreateView.as_view(), name="branch-create"),
    path("branches/<int:pk>/edit/", views.BranchUpdateView.as_view(), name="branch-update"),
    path("branches/<int:pk>/delete/", views.BranchDeleteView.as_view(), name="branch-delete"),
    # Warehouse
    path("warehouses/", views.WarehouseListView.as_view(), name="warehouse-list"),
    path("warehouses/new/", views.WarehouseCreateView.as_view(), name="warehouse-create"),
    path("warehouses/<int:pk>/edit/", views.WarehouseUpdateView.as_view(), name="warehouse-update"),
    path("warehouses/<int:pk>/delete/", views.WarehouseDeleteView.as_view(), name="warehouse-delete"),
    # Unit of Measure
    path("uom/", views.UnitOfMeasureListView.as_view(), name="uom-list"),
    path("uom/new/", views.UnitOfMeasureCreateView.as_view(), name="uom-create"),
    path("uom/<int:pk>/edit/", views.UnitOfMeasureUpdateView.as_view(), name="uom-update"),
    path("uom/<int:pk>/delete/", views.UnitOfMeasureDeleteView.as_view(), name="uom-delete"),
    # Category
    path("categories/", views.CategoryListView.as_view(), name="category-list"),
    path("categories/new/", views.CategoryCreateView.as_view(), name="category-create"),
    path("categories/<int:pk>/edit/", views.CategoryUpdateView.as_view(), name="category-update"),
    path("categories/<int:pk>/delete/", views.CategoryDeleteView.as_view(), name="category-delete"),
    # Tax Code
    path("tax-codes/", views.TaxCodeListView.as_view(), name="taxcode-list"),
    path("tax-codes/new/", views.TaxCodeCreateView.as_view(), name="taxcode-create"),
    path("tax-codes/<int:pk>/edit/", views.TaxCodeUpdateView.as_view(), name="taxcode-update"),
    path("tax-codes/<int:pk>/delete/", views.TaxCodeDeleteView.as_view(), name="taxcode-delete"),
    # Product
    path("products/", views.ProductListView.as_view(), name="product-list"),
    path("products/new/", views.ProductCreateView.as_view(), name="product-create"),
    path("products/<int:pk>/edit/", views.ProductUpdateView.as_view(), name="product-update"),
    path("products/<int:pk>/delete/", views.ProductDeleteView.as_view(), name="product-delete"),
    # Customer
    path("customers/", views.CustomerListView.as_view(), name="customer-list"),
    path("customers/new/", views.CustomerCreateView.as_view(), name="customer-create"),
    path("customers/<int:pk>/edit/", views.CustomerUpdateView.as_view(), name="customer-update"),
    path("customers/<int:pk>/delete/", views.CustomerDeleteView.as_view(), name="customer-delete"),
    # Supplier
    path("suppliers/", views.SupplierListView.as_view(), name="supplier-list"),
    path("suppliers/new/", views.SupplierCreateView.as_view(), name="supplier-create"),
    path("suppliers/<int:pk>/edit/", views.SupplierUpdateView.as_view(), name="supplier-update"),
    path("suppliers/<int:pk>/delete/", views.SupplierDeleteView.as_view(), name="supplier-delete"),
]
