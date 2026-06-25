from django.views.generic import TemplateView

from django.urls import path

app_name = "inventory"

urlpatterns = [
    path(
        "stock/",
        TemplateView.as_view(
            template_name="placeholder/coming_soon.html",
            extra_context={"module_name": "Inventory", "phase_label": "Phase 4"},
        ),
        name="stock-list",
    ),
]
