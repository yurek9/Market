"""
Docstring for apps.item.views
"""
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import NewItemForm, EditItemForm
from .models import Item, Category


@login_required  # Tylko zalogowani mogą dodawać przedmioty
def new(request):
    """Docstring for new"""
    if request.method == "POST":
        form = NewItemForm(
            request.POST, request.FILES
        )  # request.FILES jest kluczowe dla zdjęć!

        if form.is_valid():
            item = form.save(commit=False)
            item.created_by = request.user  # Przypisujemy autora
            item.save()

            return redirect("item:detail", pk=item.id)
    else:
        form = NewItemForm()

    return render(
        request,
        "item/form.html",
        {
            "form": form,
            "title": "Dodaj nowy przedmiot",
        },
    )


def detail(request, pk):
    """ Pobieramy przedmiot lub zwracamy błąd 404, jeśli nie istnieje """
    item = get_object_or_404(Item, pk=pk)

    # Pobieramy przedmioty z tej samej kategorii (powiązane ogłoszenia)
    related_items = Item.objects.filter(  # pylint: disable=E1101
        category=item.category, is_sold=False).exclude(pk=pk)[0:3]

    return render(request, 'item/detail.html', {
        'item': item,
        'related_items': related_items
    })


def items(request):
    """
    Docstring for items

    :param request: Description
    """
    query = request.GET.get("query", "")
    category_id = request.GET.get("category", "")
    # pylint: disable=E1101
    categories = Category.objects.all()  # Wszystkie kategorie dla filtra
    item_list = Item.objects.filter(is_sold=False)  # Podstawowe zapytanie
    # Filtrowanie po nazwie lub opisie (wyszukiwarka)
    if query:
        item_list = item_list.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
    # Filtrowanie po kategorii
    if category_id:
        item_list = item_list.filter(category=category_id)

    return render(request, 'item/items.html', {
        "items": item_list,
        "categories": categories,
        "query": query,
        "category_id": category_id
    })


@login_required  # Tylko zalogowani mogą edytować przedmioty
def edit(request, pk):
    """Docstring for edit"""
    item = get_object_or_404(Item, pk=pk, created_by=request.user)

    if request.method == "POST":
        form = EditItemForm(
            request.POST, request.FILES, instance=item
        )  # request.FILES jest kluczowe dla zdjęć!

        if form.is_valid():
            form.save()
            return redirect("item:detail", pk=item.pk)
    else:
        # Wypełniamy formularz danymi przedmiotu (instance=item)
        form = EditItemForm(instance=item)

    return render(
        request,
        "item/form.html",
        {
            "form": form,
            "title": "Edytuj przedmiot",
        },
    )


@login_required  # Tylko zalogowani mogą usuwać przedmioty
def delete(request, pk):
    """Docstring for delete"""
    item = get_object_or_404(Item, pk=pk, created_by=request.user)
    if request.method == "POST":
        item.delete()
        return redirect("item:items")
    return render(request, "item/delete_confirm.html", {"item": item})
