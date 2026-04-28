from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.book_available, name='book_available'),
    path('issue/', views.issue_book, name='issue_book'),
    path('return/', views.return_book, name='return_book'),
    path('fine/', views.fine_pay, name='fine_pay'),
    path('add-book/', views.add_book, name='add_book'),
    path('reports/', views.reports),

]