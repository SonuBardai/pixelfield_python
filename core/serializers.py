from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Book, Loan

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'password')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

class LoanSerializer(serializers.ModelSerializer):
    book_title = serializers.ReadOnlyField(source='book.title')
    user_username = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = Loan
        fields = '__all__'
        read_only_fields = ('user', 'loan_date', 'return_date')
