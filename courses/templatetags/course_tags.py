from django import template

register = template.Library()


@register.filter
# Шаблон получает имя модели материала для ссылки на форму его редактирования.
def model_name(item):
    return item._meta.model_name if item is not None else ""
