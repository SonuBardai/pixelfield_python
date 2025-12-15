import pytest
from core.models import User, Book, Loan
from django.utils import timezone
import datetime

@pytest.mark.django_db
def test_create_user():
    user = User.objects.create_user(username='testuser', password='password123')
    assert user.username == 'testuser'
    assert user.check_password('password123')

@pytest.mark.django_db
def test_create_book():
    book = Book.objects.create(
        title='Test Book',
        author='Test Author',
        isbn='1234567890123',
        published_date=datetime.date.today(),
        copies_available=5
    )
    assert book.title == 'Test Book'
    assert book.copies_available == 5

@pytest.mark.django_db
def test_create_loan():
    user = User.objects.create_user(username='borrower', password='password')
    book = Book.objects.create(
        title='Loan Book',
        author='Author',
        isbn='1111111111111',
        published_date=datetime.date.today(),
        copies_available=1
    )
    due_date = timezone.now() + datetime.timedelta(days=14)
    loan = Loan.objects.create(user=user, book=book, due_date=due_date)
    assert loan.book == book
    assert loan.user == user
