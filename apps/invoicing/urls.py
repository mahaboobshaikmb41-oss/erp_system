from django.views.generic import TemplateView

from django.urls import path

app_name = "invoicing"

urlpatterns = [
    path(
        "sales-invoices/",
        TemplateView.as_view(
            template_name="placeholder/coming_soon.html",
            extra_context={"module_name": "Invoicing", "phase_label": "Phase 7"},
        ),
        name="sales-invoice-list",
    ),
]
