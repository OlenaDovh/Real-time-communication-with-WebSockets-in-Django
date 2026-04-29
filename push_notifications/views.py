from django.shortcuts import render
from django.http import HttpRequest, HttpResponse


def index(request: HttpRequest) -> HttpResponse:
    """Відображає головну сторінку чату.

    Args:
        request: HTTP запит від клієнта.

    Returns:
        Відрендерена HTML сторінка чату.
    """
    return render(request, 'push_notifications/index.html')