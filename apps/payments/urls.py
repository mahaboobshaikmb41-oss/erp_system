from django.views.generic import TemplateView

from django.urls import path

app_name = "payments"

urlpatterns = [
    path(
        "",
        TemplateView.as_view(
            template_name="placeholder/coming_soon.html",
            extra_context={"module_name": "Payments", "phase_label": "Phase 8"},
        ),
        name="payment-list",
    ),
]
