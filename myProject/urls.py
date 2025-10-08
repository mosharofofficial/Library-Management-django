from django.contrib import admin
from django.urls import path
from myapp.views import *


urlpatterns = [
    path('admin/', admin.site.urls),
    # path('authors/', authorPage, name='authorPage'),

    path('', authorPage, name='authorPage'),
    path('authors/delete/<int:id>', deleteAuthor, name='deleteAuthor'),
    path('authors/update/<int:id>', updateAuthor, name='updateAuthor'),

    path('categories/', categoriesPage, name='categoriesPage'),
    path('categories/delete/<int:id>', deleteCategory, name='deleteCategory'),
    path('categories/update/<int:id>', updateCategory, name='updateCategory'),
 

    path('books/', booksPage, name='booksPage'),
    path('books/delete/<int:id>', deleteBook, name='deleteBook'),
    path('books/update/<int:id>', updateBook, name='updateBook'),
]
