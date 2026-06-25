from django.contrib.auth import logout
from django.shortcuts import redirect


class ActiveUserRequiredMiddleware:
    """
    Forces logout if a logged-in user's account is deactivated mid-session
    (e.g. an admin disables a user who still has a valid session cookie).
    Django's auth backend only blocks *new* logins for inactive users, not
    existing sessions, so this closes that gap.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        user = getattr(request, "user", None)
        if user is not None and user.is_authenticated and not user.is_active:
            logout(request)
            return redirect("accounts:login")
        return self.get_response(request)
