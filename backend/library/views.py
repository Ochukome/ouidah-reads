from django.http import JsonResponse

from .models import Book


def book_list(request):
    books = list(Book.objects.values())
    return JsonResponse({"books": books})