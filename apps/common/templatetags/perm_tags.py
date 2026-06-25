from django import template

register = template.Library()


@register.simple_tag(takes_context=True)
def has_perm(context, perm_codename):
    """Usage: {% has_perm "sales.add_salesorder" as can_add %}{% if can_add %}...{% endif %}"""
    request = context["request"]
    return request.user.has_perm(perm_codename)
