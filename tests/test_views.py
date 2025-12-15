import pytest
from rest_framework.test import APIClient
from core.models import User, Book, Loan
from django.urls import reverse
import datetime
from django.utils import timezone

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def user():
    return User.objects.create_user(username='apiuser', password='password')

@pytest.fixture
def admin_user():
    return User.objects.create_superuser(username='admin', password='password', email='admin@example.com')

@pytest.fixture
def book():
    return Book.objects.create(
        title='API Book',
        author='API Auther',
        isbn='9999999999999',
        published_date=datetime.date.today(),
        copies_available=2
    )

@pytest.mark.django_db
def test_book_list_public(api_client, book):
    url = reverse('book-list')
    response = api_client.get(url)
    assert response.status_code == 200
    assert len(response.data) == 1

@pytest.mark.django_db
def test_borrow_book(api_client, user, book):
    api_client.force_authenticate(user=user)
    url = reverse('loan-borrow')
    data = {'book_id': book.id, 'days': 7}
    response = api_client.post(url, data)
    assert response.status_code == 201
    assert Loan.objects.count() == 1
    book.refresh_from_db()
    assert book.copies_available == 1

@pytest.mark.django_db
def test_return_book(api_client, user, book):
    api_client.force_authenticate(user=user)
    due_date = timezone.now() + datetime.timedelta(days=14)
    loan = Loan.objects.create(user=user, book=book, due_date=due_date)
    book.copies_available -= 1
    book.save()
    
    url = reverse('loan-return-book', args=[loan.id])
    response = api_client.post(url)
    assert response.status_code == 200
    
    loan.refresh_from_db()
    assert loan.return_date is not None
    
    book.refresh_from_db()
    assert book.copies_available == 2
