from django.shortcuts import render, get_object_or_404
from .models import City, Attraction, CultureArticle, HistoryPeriod, CountryFact


def home(request):
    """Главная страница"""
    context = {
        'cities': City.objects.all()[:6],
        'featured_attractions': Attraction.objects.filter(is_unesco=True)[:4],
        'culture_articles': CultureArticle.objects.filter(is_featured=True)[:3],
        'facts': CountryFact.objects.all()[:6],
        'history_periods': HistoryPeriod.objects.all()[:5],
    }
    return render(request, 'main/home.html', context)


def about(request):
    """Страница 'О стране' с общей информацией"""
    context = {
        'facts': CountryFact.objects.all(),
    }
    return render(request, 'main/about.html', context)


# === ГОРОДА ===

def city_list(request):
    """Список всех городов"""
    cities = City.objects.all()
    context = {
        'cities': cities,
    }
    return render(request, 'main/city_list.html', context)


def city_detail(request, slug):
    """Детальная страница города"""
    city = get_object_or_404(City, slug=slug)
    attractions = city.attractions.all()
    context = {
        'city': city,
        'attractions': attractions,
    }
    return render(request, 'main/city_detail.html', context)


# === ДОСТОПРИМЕЧАТЕЛЬНОСТИ ===

def attraction_list(request):
    """Список всех достопримечательностей"""
    attractions = Attraction.objects.all()
    context = {
        'attractions': attractions,
    }
    return render(request, 'main/attraction_list.html', context)


def attraction_detail(request, slug):
    """Детальная страница достопримечательности"""
    attraction = get_object_or_404(Attraction, slug=slug)
    context = {
        'attraction': attraction,
    }
    return render(request, 'main/attraction_detail.html', context)


# === КУЛЬТУРА ===

def culture(request):
    """Главная страница культуры"""
    articles = CultureArticle.objects.all()
    categories = dict(CultureArticle.CATEGORY_CHOICES)
    context = {
        'articles': articles,
        'categories': categories,
    }
    return render(request, 'main/culture.html', context)


def culture_article(request, slug):
    """Статья о культуре"""
    article = get_object_or_404(CultureArticle, slug=slug)
    context = {
        'article': article,
    }
    return render(request, 'main/culture_article.html', context)


# === ИСТОРИЯ ===

def history(request):
    """Главная страница истории"""
    periods = HistoryPeriod.objects.all()
    context = {
        'periods': periods,
    }
    return render(request, 'main/history.html', context)


def history_period(request, slug):
    """Исторический период"""
    period = get_object_or_404(HistoryPeriod, slug=slug)
    context = {
        'period': period,
    }
    return render(request, 'main/history_period.html', context)
