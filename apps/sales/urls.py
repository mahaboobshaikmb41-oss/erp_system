from django.views.generic import TemplateView

from django.urls import path

app_name = "sales"

urlpatterns = [
    path(
        "orders/",
        TemplateView.as_view(
            template_name="placeholder/coming_soon.html",
            extra_context={"module_name": "Sales", "phase_label": "Phase 5"},
        ),
        name="order-list",
    ),
]
