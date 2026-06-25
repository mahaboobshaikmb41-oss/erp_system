from functools import wraps

from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied


def module_permission_required(*perm_codenames):
    """
    Decorator for function-based views, mirroring ERPPermissionRequiredMixin
    for CBVs. Usage:

        @module_permission_required("sales.add_salesorder")
        def create_order(request): ...
    """

    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def _wrapped(request, *args, **kwargs):
            if not request.user.has_perms(perm_codenames):
                raise PermissionDenied("You do not have permission to perform this action.")
            return view_func(request, *args, **kwargs)

        return _wrapped

    return decorator
