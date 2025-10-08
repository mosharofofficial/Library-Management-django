from django.shortcuts import render, redirect
from myapp.models import *


def authorPage(req):
    authors = Author.objects.all()

    if req.method == "POST":
        Author(
            name=req.POST.get('name'),
            email=req.POST.get('email'),
            biography=req.POST.get('bio')
        ).save()
        redirect('authorPage')

    context = {
        'authors': authors
    }

    return render(req, 'authorPage.html', context)


def deleteAuthor(req, id):
    if id:
        Author.objects.get(id=id).delete()
    return redirect('authorPage')


def updateAuthor(req, id):
    author = Author.objects.get(id=id)
    if req.method == "POST":

        author.name = req.POST.get('name')
        author.email = req.POST.get('email')
        author.biography = req.POST.get('bio')
        author.save()
        return redirect('authorPage')

    context = {
        'author': author
    }

    return render(req, 'authorEditPage.html', context)


def categoriesPage(req):
    categories = Category.objects.all()

    if req.method == "POST":
        Category(
            name=req.POST.get('name')
        ).save()
        redirect('categoriesPage')

    context = {
        'categories': categories
    }

    return render(req, 'categoriesPage.html', context)


def deleteCategory(req, id):
    if id:
        Category.objects.get(id=id).delete()
    return redirect('categoriesPage')


def updateCategory(req, id):
    category = Category.objects.get(id=id)
    if req.method == "POST":

        category.name = req.POST.get('name')
        category.save()
        return redirect('categoriesPage')

    context = {
        'category': category
    }

    return render(req, 'categoryEditPage.html', context)


def booksPage(req):
    books = Book.objects.all()
    categories = Category.objects.all()
    authors = Author.objects.all()

    if req.method == "POST":
        Book(
            title=req.POST.get('title'),
            description=req.POST.get('description'),
            author=Author.objects.get(id=req.POST.get('authors')),
            categories=Category.objects.get(id=req.POST.get('categories')),
            isbn=req.POST.get('isbn'),
            published_date=req.POST.get('published_date'),
            total_pages=req.POST.get('total_pages'),
            price=req.POST.get('price'),
        ).save()
        redirect('authorPage')

    context = {
        'books': books,
        'categories': categories,
        'authors': authors,
    }

    return render(req, 'booksPage.html', context)


def deleteBook(req, id):
    if id:
        Book.objects.get(id=id).delete()
    return redirect('booksPage')


def updateBook(req):
    pass
