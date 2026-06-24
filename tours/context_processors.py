from .models import Category

def category_list(request):
    return {'all_categories': Category.objects.filter(add_to_holidays=True)}

def dmc_category_list(request):
    return {'dmc_categories': Category.objects.filter(add_to_dmc=True)}