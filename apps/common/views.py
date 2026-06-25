from django.contrib import messages
from django.urls import reverse
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .mixins import ERPPermissionRequiredMixin, PaginatedListMixin


class CRUDListView(ERPPermissionRequiredMixin, PaginatedListMixin, ListView):
    """
    Generic, reusable list view used by every master-data (and later,
    transactional) screen. Subclasses set:
      - model, permission_required
      - columns: list of (header_label, dotted_attribute_path) tuples
      - update_url_name / delete_url_name: namespaced url names, e.g. "masterdata:product-update"
      - search_fields (optional): model field names to filter on via ?q=
      - page_title
    The same template (common/object_list.html) renders all of them.
    """

    template_name = "common/object_list.html"
    context_object_name = "objects"
    columns = []
    update_url_name = None
    delete_url_name = None
    create_url_name = None
    search_fields = []
    page_title = ""

    def get_queryset(self):
        qs = super().get_queryset().order_by("-id")
        query = self.request.GET.get("q")
        if query and self.search_fields:
            from django.db.models import Q

            condition = Q()
            for field in self.search_fields:
                condition |= Q(**{f"{field}__icontains": query})
            qs = qs.filter(condition)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        for obj in context[self.context_object_name]:
            obj.row_update_url = reverse(self.update_url_name, args=[obj.pk]) if self.update_url_name else None
            obj.row_delete_url = reverse(self.delete_url_name, args=[obj.pk]) if self.delete_url_name else None
        context["columns"] = self.columns
        context["create_url"] = reverse(self.create_url_name) if self.create_url_name else None
        context["page_title"] = self.page_title or self.model._meta.verbose_name_plural.title()
        context["current_q"] = self.request.GET.get("q", "")
        context["search_enabled"] = bool(self.search_fields)
        return context


class CRUDCreateView(ERPPermissionRequiredMixin, CreateView):
    """Generic create view; subclasses set model, form_class, permission_required, success_url_name, page_title."""

    template_name = "common/object_form.html"
    success_url_name = None
    page_title = ""

    def get_success_url(self):
        return reverse(self.success_url_name)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = self.page_title or f"New {self.model._meta.verbose_name.title()}"
        return context

    def form_valid(self, form):
        if hasattr(form.instance, "created_by_id"):
            form.instance.created_by = self.request.user
            form.instance.updated_by = self.request.user
        messages.success(self.request, f"{self.model._meta.verbose_name.title()} created successfully.")
        return super().form_valid(form)


class CRUDUpdateView(ERPPermissionRequiredMixin, UpdateView):
    """Generic update view; same conventions as CRUDCreateView."""

    template_name = "common/object_form.html"
    success_url_name = None
    page_title = ""

    def get_success_url(self):
        return reverse(self.success_url_name)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = self.page_title or f"Edit {self.model._meta.verbose_name.title()}"
        return context

    def form_valid(self, form):
        if hasattr(form.instance, "updated_by_id"):
            form.instance.updated_by = self.request.user
        messages.success(self.request, f"{self.model._meta.verbose_name.title()} updated successfully.")
        return super().form_valid(form)


class CRUDDeleteView(ERPPermissionRequiredMixin, DeleteView):
    """Generic delete-confirmation view; subclasses set model, permission_required, success_url_name."""

    template_name = "common/object_confirm_delete.html"
    success_url_name = None

    def get_success_url(self):
        return reverse(self.success_url_name)

    def form_valid(self, form):
        messages.success(self.request, f"{self.model._meta.verbose_name.title()} deleted successfully.")
        return super().form_valid(form)
