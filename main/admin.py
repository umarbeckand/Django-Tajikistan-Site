from django.contrib import admin
from .models import City, Attraction, CultureArticle, HistoryPeriod, CountryFact


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ['name', 'region', 'population', 'is_capital', 'created_at']
    list_filter = ['is_capital', 'region']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Attraction)
class AttractionAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'attraction_type', 'is_unesco', 'created_at']
    list_filter = ['attraction_type', 'is_unesco', 'city']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(CultureArticle)
class CultureArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'is_featured', 'created_at']
    list_filter = ['category', 'is_featured']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}


@admin.register(HistoryPeriod)
class HistoryPeriodAdmin(admin.ModelAdmin):
    list_display = ['title', 'period_type', 'year_range', 'order']
    list_filter = ['period_type']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}


@admin.register(CountryFact)
class CountryFactAdmin(admin.ModelAdmin):
    list_display = ['title', 'value', 'order']
    list_editable = ['order']
