from django.shortcuts import render, redirect

def home(request):
    return render(request, 'home.html', {'active_page': 'home'})

def news(request):
    return render(request, 'news.html', {'active_page': 'news', 'current_path': request.path})

def management(request):
    return render(request, 'management.html', {'active_page': 'management', 'current_path': request.path})

def about(request):
    return render(request, 'about.html', {'active_page': 'about', 'current_path': request.path})

def contacts(request):
    return render(request, 'contacts.html', {'active_page': 'contacts', 'current_path': request.path})


def contacts_branch(request, country):
    branches = {
        'ukraine': {
            'title': 'Филиал в Украине (Одесса)',
            'desc': 'Главный клинический центр интервенционной кардиологии и нейростимуляции.',
            'address': 'г. Одесса, Приморский район, ул. Медицинская, 14',
            'phone': '+38 (048) 700-12-34',
            'hours': 'Пн–Сб: 08:00 – 20:00'
        },

        'germany': {
            'title': 'Филиал в Германии (Берлин)',
            'desc': 'Клиника интервенционной кардиоэлектрофизиологии и малоинвазивной хирургии.',
            'address': 'Berlin, Charitéplatz 1',
            'phone': '+49 30 450 50 12',
            'hours': 'Пн–Пт: 08:00 – 19:00'
        },

        'switzerland': {
            'title': 'Филиал в Швейцарии (Цюрих)',
            'desc': 'Центр нейромодуляции, глубокой стимуляции мозга (DBS) и сосудистой микрохирургии.',
            'address': 'Zürich, Rämistrasse 100',
            'phone': '+41 44 255 11 11',
            'hours': 'Пн–Пт: 08:30 – 18:30'
        }
    }

    return render(request, 'contacts_branch.html', {
        'active_page': 'contacts',
        'current_path': request.path,
        'branch': branches.get(country)
    })



def news_category(request, category):
    categories = {
        'cardio': {
            'title': 'Новости кардиоэлектрофизиологии',
            'desc': 'Разработки в области микрокардиостимуляторов и радиочастотной абляции.',
            'card_title': 'Беспроводные стимуляторы нового поколения (2026)',
            'card_text': 'Внедрена методика малоинвазивной имплантации капсульных кардиостимуляторов без электродов.'
        },
        'neuro': {
            'title': 'Новости нейромодуляции и сосудов',
            'desc': 'Современные протоколы восстановления мозгового кровотока и нейростимуляции.',
            'card_title': 'Точная 3D-навигация при глубокой стимуляции мозга',
            'card_text': 'Обновлено программное обеспечение нейронавигации для лечения тремора и хронических болей.'
        }
    }
    return render(request, 'news_category.html', {
        'active_page': 'news',
        'current_path': request.path,
        'cat': categories.get(category)
    })

def redirect_to_home(request, unmatched_path=None):
    return redirect('home')
