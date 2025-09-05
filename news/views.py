from django.shortcuts import render
from django.http import HttpRequest, HttpResponse

from .models import Category, News
from .forms import CommentForm


def home(request: HttpRequest):
    newses = News.objects.all()
    categories = Category.objects.all()

    context = {
        "newses": newses,
        "categories": categories,
        "title": "Barcha maqolalar"
    }

    return render(request, "news/index.html", context)


def news_by_category(request, category_id: int):
    newses = News.objects.filter(category_id=category_id)
    categories = Category.objects.all()

    context = {
        "newses": newses,
        "categories": categories,
        "title": Category.objects.get(pk=category_id).name
    }
    return render(request, "news/index.html", context)


def news_detail(request: HttpRequest, pk: int):
    categories = Category.objects.all()
    news = News.objects.get(pk=pk)
    form = CommentForm()

    news.views += 1
    news.save()
    context = {
        "news": news,
        "categories": categories,
        "title": news.title,
        "form": form,
    }
    return render(request, "news/news-detail.html", context)

def save_comments(request: HttpRequest, News_pk: int):
    if request.method == "POST":
        news = News.objects.get(pk=News_pk)

