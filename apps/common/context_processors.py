def company_context(request):
    """
    Exposes the active company/branch for the logged-in user to every
    template (navbar, footer, etc.). Returns empty values until the
    masterdata app and accounts.User.branch are populated (Phase 3+).
    """
    branch = getattr(getattr(request, "user", None), "branch", None)
    company = getattr(branch, "company", None) if branch else None
    return {
        "active_branch": branch,
        "active_company": company,
    }
