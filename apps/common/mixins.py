from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin


class ERPPermissionRequiredMixin(LoginRequiredMixin, PermissionRequiredMixin):
    """
    Standard mixin for every business CBV in the ERP: requires login first
    (so anonymous users are redirected to login, not given a 403), then
    checks the Django permission(s) listed in `permission_required`.
    """

    raise_exception = False  # redirect to login/permission-denied page instead of raising


class PaginatedListMixin:
    """Consistent pagination across every list view unless explicitly overridden."""

    paginate_by = 25
