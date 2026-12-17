from django.shortcuts import render, redirect

from services import models
from .models import Employee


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


def contacts_branch(request, country):
    ua_employees = [
        Employee(name='Светлана', lastname='Карасёва', appointment='аритмолог', experience=25, salary=6100),
        Employee(name='Георгий', lastname='Соколов', appointment='нейрохирург', experience=15, salary=6100),
        Employee(name='Леонид', lastname='Пономарёв', appointment='нейрофизиолог', experience=30, salary=5400),
        Employee(name='Виталий', lastname='Словухин', appointment='кардиохирург', experience=9, salary=7300),
    ]

    de_employees = [
        Employee(name='Clara', lastname='Lindner', appointment='аритмолог', experience=25, salary=85000),
        Employee(name='Maximilian', lastname='Adler', appointment='нейрохирург', experience=15, salary=87000),
        Employee(name='Hannah', lastname='Rosenfeld', appointment='нейрофизиолог', experience=30, salary=82000),
        Employee(name='Lukas', lastname='Berg', appointment='кардиохирург', experience=9, salary=90000),
    ]

    ch_employees = [
        Employee(name='Sina', lastname='Meier', appointment='аритмолог', experience=25, salary=186200),
        Employee(name='Nico', lastname='Keller', appointment='нейрохирург', experience=15, salary=192600),
        Employee(name='Elena', lastname='Brunner', appointment='нейрофизиолог', experience=30, salary=171200),
        Employee(name='Lukas', lastname='Frei', appointment='кардиохирург', experience=9, salary=203300),
    ]

    branches = {
        'ukraine': {
            'title': 'Украина (Одесса)',
            'department': 'Кардио-нейро блок и эндоваскулярная хирургия',
            'desc': 'Главный клинический центр интервенционной кардиологии, электрофизиологии и нейростимуляции.',
            'address': 'г. Одесса, ул. Тенистая, 8',
            'phone': '+38 (048) 705-40-50',
            'email': 'ua@cardioneuro.ua',
            'hours': 'Пн–Сб: 08:00 – 20:00',
            'currency': 'EUR',
            'staff': ua_employees,
        },
        'germany': {
            'title': 'Германия (Мюнхен)',
            'department': 'Центр сосудистой и функциональной нейрохирургии',
            'desc': 'Европейский центр малоинвазивной хирургии сосудов головного мозга и имплантации кардиостимуляторов.',
            'address': 'Maximilianstraße 34, 80539 München',
            'phone': '+49 (89) 412-08-90',
            'email': 'de@cardioneuro.eu',
            'hours': 'Пн–Пт: 08:00 – 19:00',
            'currency': 'EUR',
            'staff': de_employees,
        },
        'switzerland': {
            'title': 'Швейцария (Цюрих)',
            'department': 'Институт нейромодуляции и сложной кардиоритмологии',
            'desc': 'Исследовательский и клинический госпиталь высокоточной нейромодуляции и реконструктивной кардиохирургии.',
            'address': 'Bahnhofstrasse 52, 8001 Zürich',
            'phone': '+41 (44) 580-24-10',
            'email': 'ch@cardioneuro.ch',
            'hours': 'Пн–Сб: 07:30 – 19:30',
            'currency': 'EUR',
            'staff': ch_employees,
        },
    }

    context = {
        'active_page': 'contacts',
        'current_path': request.path,
        'selected_country': country,
        'branch': branches.get(country),
        'clinic': {
            'name': 'CardioNeuro Pulse',
            'specialization': 'Международный клинический центр интервенционной кардиологии и нейрохирургии',
            'emergency_phone': '+38 (048) 705-40-50',
            'email': 'info@cardioneuro.ua',
            'is_24_7': True,
            'founded_year': 2012,
        },
        'branches': branches,
        'page_info': {
            'section_title': 'Международные клинические центры и ведущие специалисты',
            'subtitle': 'Мультидисциплинарные команды кардиохирургов, аритмологов и нейрохирургов',
            'salary_note': 'Ежемесячный оклад указан в валюте Евро',
        },
    }

    return render(request, 'contacts_branch.html', context)

