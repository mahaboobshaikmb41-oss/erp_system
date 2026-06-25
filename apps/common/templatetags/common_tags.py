from django import template

register = template.Library()


@register.filter
def get_attr(obj, attr_path):
    """
    Resolves a dotted attribute path at render time, e.g. {{ object|get_attr:"category.name" }}.
    Powers the generic list template so one table layout works for every model.
    """
    value = obj
    for part in attr_path.split("."):
        value = getattr(value, part, "")
        if callable(value):
            value = value()
    return value
