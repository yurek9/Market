"""
Docstring for conversation.views
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from item.models import Item
from .models import Conversation, ConversationMessage
from .forms import ConversationMessageForm


@login_required
def new_conversation(request, item_pk):
    """
    Docstring for new_conversation

    :param request: Description
    :param item_pk: Description
    """
    item = get_object_or_404(Item, pk=item_pk)

    # Nie pozwól właścicielowi pisać do samego siebie
    if item.created_by == request.user:
        return redirect("conversation:detail")

    # Sprawdź, czy rozmowa o ten przedmiot już istnieje
    #  między tymi użytkownikami
    # pylint: disable=E1101
    conversations = Conversation.objects.filter(item=item).filter(
        members__in=[request.user.id]
    )

    # Bezpieczeństwo typu: Wyraźnie sprawdzamy,
    # czy existing_conversation nie jest None,
    # zanim spróbujemy dobrać się do jego klucza głównego (pk).
    # wywołujemy zapytania do bazy danych .first()
    existing_conversation = conversations.first()
    if existing_conversation:  # co gwarantuje mu,
        # że wewnątrz tego bloku zmienna nie jest typem None.
        return redirect("conversation:detail", pk=existing_conversation.pk)

    if request.method == "POST":
        form = ConversationMessageForm(request.POST)

        if form.is_valid():
            # Tworzymy konwersację
            conversation = Conversation.objects.create(item=item)
            conversation.members.add(request.user)
            conversation.members.add(item.created_by)
            conversation.save()

            # Zapisujemy wiadomość
            conversation_message = form.save(commit=False)
            conversation_message.conversation = conversation
            conversation_message.created_by = request.user
            conversation_message.save()

            return redirect("item:detail", pk=item_pk)
    else:
        form = ConversationMessageForm()

    return render(
        request, "conversation/new.html", {"form": form, "item": item})


@login_required
def inbox(request):
    """
    # Pobieramy wszystkie konwersacje, do których należy użytkownik
    """
    conversations = Conversation.objects.filter(  # pylint: disable=E1101
        members__in=[request.user.id])
    return render(
        request, "conversation/inbox.html", {"conversations": conversations})


@login_required
def detail(request, pk):
    """
    # Pobieramy konwersację, upewniając się, że użytkownik jest jej członkiem
    """

    conversation = Conversation.objects.filter(  # pylint: disable=E1101
        members__in=[request.user.id]
    ).get(pk=pk)
    # Oznaczanie wiadomości jako przeczytane
    # Pobieramy wiadomości,
    # których użytkownik NIE jest autorem i które są jeszcze nieprzeczytane
    # unread_messages = conversation.messages.filter(is_read=False).exclude(
    # created_by=request.user
    # Użyj tego (pobieramy wiadomości przez ich własny model):
    # pylint: disable=E1101
    unread_messages = ConversationMessage.objects.filter(
        conversation=conversation, is_read=False
    ).exclude(created_by=request.user)
    unread_messages.update(is_read=True)
    #  kupujący wysyła wiadomość do Sprzedawcy.
    #  U Sprzedawcy w menu przy "Wiadomościach" pojawia się czerwona jedynka
    #  (ponieważ wiadomość ma is_read=False i nie on jest autorem).
    #  Sprzedawca klika w wiadomość i wchodzi w widok detail.
    #  Widok detail znajduje wszystkie nieprzeczytane wiadomości od Kupującego
    #  w tej rozmowie i zmienia ich is_read na True.
    #  Po odświeżeniu strony lub przejściu dalej,
    #  licznik w menu u Sprzedawcy znika

    if request.method == "POST":
        form = ConversationMessageForm(request.POST)

        if form.is_valid():
            conversation_message = form.save(commit=False)
            conversation_message.conversation = conversation
            conversation_message.created_by = request.user
            conversation_message.save()

            # Aktualizujemy datę modyfikacji konwersacji,
            #  by wskoczyła na górę listy
            conversation.save()

            return redirect("conversation:detail", pk=pk)
    else:
        form = ConversationMessageForm()

    return render(
        request,
        "conversation/detail.html",
        {"conversation": conversation, "form": form},
    )
