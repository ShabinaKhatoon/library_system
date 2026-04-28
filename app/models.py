
from django.db import models
from django.contrib.auth.models import User

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    serial_no = models.CharField(max_length=100)
    book_type = models.CharField(max_length=10, default='book')
    available = models.BooleanField(default=True)

class Membership(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    membership_no = models.CharField(max_length=100)
    duration = models.CharField(max_length=10, default='6')
    active = models.BooleanField(default=True)

class IssueBook(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    issue_date = models.DateField()
    return_date = models.DateField()
    remarks = models.TextField(blank=True, null=True)

class ReturnBook(models.Model):
    issue = models.ForeignKey(IssueBook, on_delete=models.CASCADE)
    actual_return_date = models.DateField()
    fine_paid = models.BooleanField(default=False)