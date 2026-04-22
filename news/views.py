from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

from .models import News
from .forms import NewsForm

# Create your views here.
@login_required
def add_news(request):
    if request.method == 'POST':
        form = NewsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('news')
    else:        
        form = NewsForm()
    return render(request, "news/add_news.html", {"form": form})

@login_required
def del_news(request, news_id):
    news = News.objects.get(id=news_id)
    news.delete()
    return redirect('news')
   

def news_list(request):
    allnews = News.objects.all()
    paginator = Paginator(allnews, 5)  # Show 5 news per page
    page_number = request.GET.get('page')
    news = paginator.get_page(page_number)
    return render(request, "news/news_list.html", {"news": news})

def news_detail(request, id):
    news = News.objects.get(id=id)
    return render(request, "news/news_detail.html", {"news": news})

@login_required
def edit_news(request, news_id):
    news = News.objects.get(id=news_id)
    if request.method == 'POST':
        form = NewsForm(request.POST, instance=news)
        if form.is_valid():
            form.save()
            return redirect('news_detail', id=news_id)
    else:
        form = NewsForm(instance=news)
    return render(request, "news/edit_news.html", {"form": form, "news": news})