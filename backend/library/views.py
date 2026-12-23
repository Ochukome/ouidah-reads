import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import Book, Loan, Member


def book_list(request):
    books = list(Book.objects.values())
    return JsonResponse({"books": books})


@csrf_exempt
def borrow_book(request):
    if request.method != "POST":
        return JsonResponse({"error": "Use POST"}, status=405)

    data = json.loads(request.body)

    try:
        member = Member.objects.get(id=data.get("member_id"))
        book = Book.objects.get(id=data.get("book_id"))
    except (Member.DoesNotExist, Book.DoesNotExist):
        return JsonResponse({"error": "Member or book not found"}, status=404)

    if not book.available:
        return JsonResponse({"error": "This book is already on loan"}, status=400)

    Loan.objects.create(member=member, book=book)
    book.available = False
    book.save()

    return JsonResponse({"message": "Borrowed"}, status=201)