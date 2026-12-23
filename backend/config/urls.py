from django.contrib import admin
from django.urls import path

from library import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/books/", views.book_list),
    path("api/borrow/", views.borrow_book),
]