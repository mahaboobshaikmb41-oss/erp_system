from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView


class HomeView(LoginRequiredMixin, TemplateView):
    """
    Placeholder dashboard for Phase 1/2. Real KPI cards (open sales orders,
    low-stock alerts, outstanding receivables, etc.) are wired up in
    Phase 9 once sales/inventory/invoicing models exist.
    """

    template_name = "dashboard/home.html"
