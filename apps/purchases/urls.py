from django.views.generic import TemplateView

from django.urls import path

app_name = "purchases"

urlpatterns = [
    path(
        "orders/",
        TemplateView.as_view(
            template_name="placeholder/coming_soon.html",
            extra_context={"module_name": "Purchases", "phase_label": "Phase 6"},
        ),
        name="order-list",
    ),
]
