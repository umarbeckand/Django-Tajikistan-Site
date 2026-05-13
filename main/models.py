from django.db import models


class City(models.Model):
    """Модель для городов Таджикистана"""
    name = models.CharField(max_length=100, verbose_name='Название')
    slug = models.SlugField(unique=True, verbose_name='URL')
    description = models.TextField(verbose_name='Описание')
    population = models.PositiveIntegerField(verbose_name='Население', null=True, blank=True)
    region = models.CharField(max_length=100, verbose_name='Область/Регион')
    image = models.ImageField(upload_to='cities/', verbose_name='Изображение', null=True, blank=True)
    is_capital = models.BooleanField(default=False, verbose_name='Столица')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Город'
        verbose_name_plural = 'Города'
        ordering = ['-is_capital', 'name']
    
    def __str__(self):
        return self.name


class Attraction(models.Model):
    """Модель для достопримечательностей"""
    ATTRACTION_TYPES = [
        ('nature', 'Природа'),
        ('history', 'История'),
        ('culture', 'Культура'),
        ('architecture', 'Архитектура'),
        ('religious', 'Религиозный'),
    ]
    
    name = models.CharField(max_length=200, verbose_name='Название')
    slug = models.SlugField(unique=True, verbose_name='URL')
    description = models.TextField(verbose_name='Описание')
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='attractions', verbose_name='Город')
    attraction_type = models.CharField(max_length=20, choices=ATTRACTION_TYPES, verbose_name='Тип')
    image = models.ImageField(upload_to='attractions/', verbose_name='Изображение', null=True, blank=True)
    location = models.CharField(max_length=255, verbose_name='Точное местоположение', blank=True)
    is_unesco = models.BooleanField(default=False, verbose_name='Объект ЮНЕСКО')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Достопримечательность'
        verbose_name_plural = 'Достопримечательности'
        ordering = ['-is_unesco', 'name']
        
    
    def __str__(self):
        return f"{self.name} ({self.city.name})"


class CultureArticle(models.Model):
    """Модель для статей о культуре"""
    CATEGORY_CHOICES = [
        ('traditions', 'Традиции'),
        ('cuisine', 'Кухня'),
        ('music', 'Музыка и танцы'),
        ('crafts', 'Ремесла'),
        ('language', 'Язык и литература'),
        ('holidays', 'Праздники'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    slug = models.SlugField(unique=True, verbose_name='URL')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, verbose_name='Категория')
    content = models.TextField(verbose_name='Содержание')
    image = models.ImageField(upload_to='culture/', verbose_name='Изображение', null=True, blank=True)
    is_featured = models.BooleanField(default=False, verbose_name='На главной')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Статья о культуре'
        verbose_name_plural = 'Статьи о культуре'
        ordering = ['-is_featured', '-created_at']
    
    def __str__(self):
        return self.title


class HistoryPeriod(models.Model):
    """Модель для исторических периодов"""
    PERIOD_CHOICES = [
        ('ancient', 'Древность'),
        ('medieval', 'Средневековье'),
        ('modern', 'Новое время'),
        ('soviet', 'Советский период'),
        ('independence', 'Независимость'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='Название периода')
    slug = models.SlugField(unique=True, verbose_name='URL')
    period_type = models.CharField(max_length=20, choices=PERIOD_CHOICES, verbose_name='Тип периода')
    year_start = models.IntegerField(verbose_name='Год начала', null=True, blank=True)
    year_end = models.IntegerField(verbose_name='Год окончания', null=True, blank=True)
    content = models.TextField(verbose_name='Содержание')
    image = models.ImageField(upload_to='history/', verbose_name='Изображение', null=True, blank=True)
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок отображения')
    
    class Meta:
        verbose_name = 'Исторический период'
        verbose_name_plural = 'Исторические периоды'
        ordering = ['order', 'year_start']
    
    def __str__(self):
        return self.title
    
    @property
    def year_range(self):
        if self.year_start and self.year_end:
            return f"{self.year_start} — {self.year_end}"
        elif self.year_start:
            return f"с {self.year_start}"
        elif self.year_end:
            return f"до {self.year_end}"
        return ""


class CountryFact(models.Model):
    """Модель для фактов о стране"""
    title = models.CharField(max_length=100, verbose_name='Заголовок')
    value = models.CharField(max_length=200, verbose_name='Значение')
    icon = models.CharField(max_length=50, verbose_name='Иконка (CSS класс)', blank=True)
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок')
    
    class Meta:
        verbose_name = 'Факт о стране'
        verbose_name_plural = 'Факты о стране'
        ordering = ['order']
    
    def __str__(self):
        return f"{self.title}: {self.value}"
