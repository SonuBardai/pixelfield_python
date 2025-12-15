from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Book, Loan

admin.site.register(User, UserAdmin)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'isbn', 'copies_available')
    search_fields = ('title', 'author', 'isbn')

@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'loan_date', 'due_date', 'return_date')
    list_filter = ('return_date', 'loan_date')
    search_fields = ('user__username', 'book__title')
