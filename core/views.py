from rest_framework import viewsets, permissions, status, generics
from rest_framework.response import Response
from rest_framework.decorators import action
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import Book, Loan
from .serializers import UserSerializer, BookSerializer, LoanSerializer
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
import datetime

User = get_user_model()

class UserRegistrationView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            permission_classes = [AllowAny]
        else:
            permission_classes = [IsAdminUser]
        return [permission() for permission in permission_classes]

class LoanViewSet(viewsets.ModelViewSet):
    serializer_class = LoanSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_staff:
            return Loan.objects.all()
        return Loan.objects.filter(user=self.request.user)

    @action(detail=False, methods=['post'])
    def borrow(self, request):
        book_id = request.data.get('book_id')
        days = request.data.get('days', 14)
        
        book = get_object_or_404(Book, pk=book_id)
        
        if book.copies_available < 1:
            return Response({'error': 'No copies available'}, status=status.HTTP_400_BAD_REQUEST)
        
        due_date = timezone.now() + datetime.timedelta(days=int(days))
        
        loan = Loan.objects.create(
            user=request.user,
            book=book,
            due_date=due_date
        )
        
        book.copies_available -= 1
        book.save()
        
        return Response(LoanSerializer(loan).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def return_book(self, request, pk=None):
        loan = self.get_object()
        
        if loan.return_date:
            return Response({'error': 'Book already returned'}, status=status.HTTP_400_BAD_REQUEST)
            
        loan.return_date = timezone.now()
        loan.save()
        
        book = loan.book
        book.copies_available += 1
        book.save()
        
        return Response(LoanSerializer(loan).data)
