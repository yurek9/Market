"""
Docstring for dashboard.views
"""
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from item.models import Item


@login_required
def index(request):
    """ Pobieramy przedmioty zalogowanego użytkownika """
    # pylint: disable=E1101
    items = Item.objects.filter(created_by=request.user)
    user_instance = request.user
    return render(
        request,
        "dashboard/index.html",
        {
            "items": items,
            "user_profile": user_instance,
        },
    )
