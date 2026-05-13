# 🇹🇯 Таджикистан — Django Web Application

Веб-приложение о Таджикистане, созданное на фреймворке Django. Сайт содержит информацию об истории, культуре, городах и достопримечательностях страны.

## 📁 Структура проекта

```
tajikistan_project/
├── manage.py                 # Главный файл управления Django
├── requirements.txt          # Зависимости проекта
├── README.md                 # Этот файл
├── db.sqlite3               # База данных (создаётся после миграций)
│
├── tajikistan/              # Конфигурация проекта
│   ├── __init__.py
│   ├── settings.py          # Настройки Django
│   ├── urls.py              # Главные URL-маршруты
│   ├── wsgi.py              # WSGI конфигурация
│   └── asgi.py              # ASGI конфигурация
│
├── main/                    # Главное приложение
│   ├── __init__.py
│   ├── models.py            # Модели данных
│   ├── views.py             # Представления (контроллеры)
│   ├── urls.py              # URL-маршруты приложения
│   ├── admin.py             # Настройки админ-панели
│   ├── apps.py              # Конфигурация приложения
│   └── templates/
│       └── main/            # HTML-шаблоны
│           ├── base.html           # Базовый шаблон с навигацией
│           ├── home.html           # Главная страница
│           ├── about.html          # О стране
│           ├── city_list.html      # Список городов
│           ├── city_detail.html    # Детали города
│           ├── attraction_list.html    # Список достопримечательностей
│           ├── attraction_detail.html  # Детали достопримечательности
│           ├── culture.html        # Культура
│           ├── culture_article.html    # Статья о культуре
│           ├── history.html        # История
│           └── history_period.html # Исторический период
│
└── static/                  # Статические файлы (CSS, JS, изображения)
    └── (создаётся при необходимости)
```

## 🚀 Установка и запуск

### 1. Клонирование и переход в директорию

```bash
cd tajikistan_project
```

### 2. Создание виртуального окружения

```bash
python -m venv venv
```

### 3. Активация виртуального окружения

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 5. Применение миграций базы данных

```bash
python manage.py migrate
```

### 6. Создание суперпользователя (для админ-панели)

```bash
python manage.py createsuperuser
```

Введите имя пользователя, email и пароль.

### 7. Запуск сервера разработки

```bash
python manage.py runserver
```

### 8. Открытие сайта

Перейдите в браузере по адресу: **http://127.0.0.1:8000/**

Админ-панель доступна по адресу: **http://127.0.0.1:8000/admin/**

## 📋 Модели данных

### City (Город)
- `name` — Название города
- `slug` — URL-идентификатор
- `description` — Описание
- `population` — Население
- `region` — Область/регион
- `image` — Изображение
- `is_capital` — Флаг столицы

### Attraction (Достопримечательность)
- `name` — Название
- `slug` — URL-идентификатор
- `description` — Описание
- `city` — Связь с городом
- `attraction_type` — Тип (природа, история, культура, архитектура, религиозный)
- `image` — Изображение
- `location` — Точное местоположение
- `is_unesco` — Объект ЮНЕСКО

### CultureArticle (Статья о культуре)
- `title` — Заголовок
- `slug` — URL-идентификатор
- `category` — Категория (традиции, кухня, музыка, ремесла, язык, праздники)
- `content` — Содержание
- `image` — Изображение
- `is_featured` — На главной странице

### HistoryPeriod (Исторический период)
- `title` — Название периода
- `slug` — URL-идентификатор
- `period_type` — Тип периода (древность, средневековье, новое время, советский период, независимость)
- `year_start` — Год начала
- `year_end` — Год окончания
- `content` — Содержание
- `order` — Порядок отображения

### CountryFact (Факт о стране)
- `title` — Заголовок
- `value` — Значение
- `icon` — CSS-класс иконки
- `order` — Порядок отображения

## 🌐 URL-маршруты

| URL | Описание |
|-----|----------|
| `/` | Главная страница |
| `/about/` | О стране |
| `/cities/` | Список городов |
| `/cities/<slug>/` | Детали города |
| `/attractions/` | Список достопримечательностей |
| `/attractions/<slug>/` | Детали достопримечательности |
| `/culture/` | Культура |
| `/culture/<slug>/` | Статья о культуре |
| `/history/` | История |
| `/history/<slug>/` | Исторический период |
| `/admin/` | Админ-панель |

## 🎨 Особенности дизайна

- **Цветовая схема**: Зелёный (#006400, #228B22) — символ природы и гор, золотой (#FFD700) — символ солнца, красный (#8B0000, #DC143C) — национальные цвета флага
- **Адаптивный дизайн**: Сайт корректно отображается на мобильных устройствах
- **Навигация**: Удобное меню в шапке сайта
- **Карточки**: Современный дизайн карточек для отображения контента
- **Таймлайн**: Визуализация исторических периодов

## 🛠️ Дополнительные команды

### Заполнение базы данных тестовыми данными

Создайте файл `main/management/commands/seed.py`:

```python
from django.core.management.base import BaseCommand
from main.models import City, Attraction, CultureArticle, HistoryPeriod

class Command(BaseCommand):
    help = 'Заполняет базу данных тестовыми данными'
    
    def handle(self, *args, **kwargs):
        # Создание городов
        dushanbe = City.objects.create(
            name='Душанбе',
            slug='dushanbe',
            description='Столица Таджикистана...',
            population=1000000,
            region='Районы республиканского подчинения',
            is_capital=True
        )
        self.stdout.write(self.style.SUCCESS('База данных заполнена!'))
```

Запуск:
```bash
python manage.py seed
```

### Сбор статических файлов (для production)

```bash
python manage.py collectstatic
```

### Создание резервной копии базы данных

```bash
python manage.py dumpdata > backup.json
```

### Восстановление из резервной копии

```bash
python manage.py loaddata backup.json
```

## 📄 Лицензия

Проект создан в образовательных целях.

---

**Автор**: Django Developer  
**Дата создания**: 2024
