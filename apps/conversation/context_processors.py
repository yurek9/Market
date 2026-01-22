"""
licznik wiadomości, który będzie widoczny na każdej podstronie
(w pasku nawigacji), użyjemy mechanizmu Context Processor.
Dzięki temu nie będziemy musieli dodawać logiki liczenia wiadomości
do każdego widoku z osobna.
"""

from .models import ConversationMessage


def conversations_counter(request):
    """ Zwraca liczbę nieprzeczytanych wiadomości dla zalogowanego użytkownika
    """
    if request.user.is_authenticated:
        # Liczymy wiadomości, które:
        # 1. Należą do konwersacji, których użytkownik jest członkiem
        # 2. Nie zostały wysłane przez użytkownika
        # 3. Mają status is_read = False
        # 4. usuwa ewentualne duplikaty
        # (np. jeśli użytkownik jest przypisany do konwersacji wielokrotnie.distinct()).
        # 5. zwraca liczbę unikalnych wiadomości spełniających powyższe warunki .count()
        unread_count = (
            ConversationMessage.objects.filter(  # pylint: disable=E1101
                conversation__members__in=[request.user.id], is_read=False
            )
            .exclude(created_by=request.user).distinct().count()
        )
    else:
        unread_count = 0

    return {"unread_conversations_count": unread_count}
