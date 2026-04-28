from django.shortcuts import render, redirect
from .models import Book,IssueBook,ReturnBook
from datetime import date, timedelta


def calculate_fine(issue_date, return_date):
    issue = issue_date
    ret = return_date

    days = (ret - issue).days

    if days > 15:
        return (days - 15) * 10   # ₹10 per extra day
    return 0

def reports(request):
    issued = IssueBook.objects.all()
    returned = ReturnBook.objects.all()

    return render(request, "reports.html", {
        "issued": issued,
        "returned": returned
    })

def dashboard(request):
    return render(request, "dashboard.html")

def book_available(request):
    books = Book.objects.all()
    return render(request, "book_available.html", {"books": books})


def issue_book(request):
    books = Book.objects.filter(available=True)

    if request.method == "POST":
        book_id = request.POST.get('book')
        issue_date = request.POST.get('issue_date')
        return_date = request.POST.get('return_date')

        book = Book.objects.get(id=book_id)

        IssueBook.objects.create(
            user=request.user,
            book=book,
            issue_date=issue_date,
            return_date=return_date
        )

        # ⭐ mark book unavailable
        book.available = False
        book.save()

        return redirect('/books/')

    return render(request, "issue_book.html", {"books": books})


def return_book(request):
    issues = IssueBook.objects.all()

    if request.method == "POST":
        issue_id = request.POST.get('issue')
        return_date = request.POST.get('return_date')

        issue = IssueBook.objects.get(id=issue_id)

        # ⭐ make book available again
        issue.book.available = True
        issue.book.save()

        ReturnBook.objects.create(
            issue=issue,
            actual_return_date=return_date,
            fine_paid='fine_paid' in request.POST
        )

        return redirect('/fine/')

    return render(request, "return_book.html", {"issues": issues})

def fine_pay(request):
    data = ReturnBook.objects.all()
    return render(request, "fine_pay.html", {"data": data})

    

def add_book(request):
    if request.method == "POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        serial_no = request.POST.get('serial_no')

        if not title or not author or not serial_no:
            return render(request, "add_book.html", {"error": "All fields required"})

        Book.objects.create(
            title=title,
            author=author,
            serial_no=serial_no,
            available=True
        )

        return redirect('/books/')

    return render(request, "add_book.html")