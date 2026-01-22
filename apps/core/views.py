"""
Docstring for apps.core.views
"""
from django.shortcuts import render
from item.models import Item  # Pamiętaj o sys.path - nie trzeba apps.item!


def index(request):
    """
    View function for the index page.
    """
    # Pobieramy 6 najnowszych przedmiotów
    # pylint: disable=E1101
    items = Item.objects.filter(is_sold=False).order_by("-created_at")[0:6]
    context = {'items': items}
    return render(request, 'core/index.html', context)


def about(request):
    """
    View function for the about page.
    """
    return render(request, 'core/about.html')


def contact(request):
    """
    View function for the contact page.
    """
    return render(request, 'core/contact.html')
