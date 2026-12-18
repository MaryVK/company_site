from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from services import models
from .models import Employee, Department, Equipment, PatientReview, ConsultationRequest, ClinicalTrial
from django.contrib.auth.decorators import login_required
from rest_framework.decorators import api_view
from django.http import JsonResponse
from rest_framework.response import Response

USERS_DB = {}

# если польз-ль уже авторизован, то пускаю на главную страницу

def login_view(request):
    if request.session.get('user_login'):
        return redirect('home')

    error = None
    if request.method == 'POST':
        login = request.POST.get('login', '').strip()
        password = request.POST.get('password', '')


        user = USERS_DB.get(login)
        if user and user['password'] == password:
            request.session['user_login'] = login
            return redirect('home')
        else:
            error = 'Неверный логин или пароль'
    return render(request, 'main/login.html', {'error': error})

def register_view(request):
    if request.session.get == 'user_login':
        return redirect('home')

    error = None

    if request.method == 'POST':
        login = request.POST.get('login', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        password_confirm = request.POST.get('password_confirm', '')

        if not login or not email or not password:
            error = 'Все поля должны быть заполнены'
        elif login in USERS_DB:
            error = 'Такой логин уже занят'
        elif password != password_confirm:
            error = 'Пароли не совпадают'
        else:
            USERS_DB[login] = {
                'email': email,
                'password': password,
            }
            request.session['user_login'] = login
            return redirect('home')
    return render(request, 'main/register.html', {'error': error})


def logout_view(request):
    request.session.pop('user_login', None)
    return redirect('login')


def home(request):
    user_login = request.session.get('user_login', None)
    if not user_login:
        return redirect('login')

    return render(request, 'home.html', {'user_login' : user_login})

@api_view(['GET'])
def api_diagnostics_list(request):
    data = [
        {"id": 1, "title": "Электрокардиограмма (ЭКГ)", "price": 450},
        {"id": 2, "title": "Электроэнцелофалограмма (ЭЭГ)", "price": 800},
        {"id": 3, "title": "УЗИ сосудов и шеи", "price": 950},
    ]
    return JsonResponse(data, safe = False)

def custom_admin(request):
    if request.method == "POST":
        action = request.POST.get('action')

        if action == 'create_department':
            Department.objects.create(
                name=request.POST.get('name'),
                code=request.POST.get('code'),
                head_name=request.POST.get('head_name'),
                beds_count=int(request.POST.get('beds_count')),
            )
            messages.success(request, "Отделение добавлено!")

        elif action == 'update_department':
            obj = get_object_or_404(Department, id=request.POST.get('item_id'))
            obj.name = request.POST.get('name')
            obj.code = request.POST.get('code')
            obj.head_name = request.POST.get('head_name')
            obj.beds_count = int(request.POST.get('beds_count'))
            obj.save()
            messages.success(request, f'Отделение "{obj.name}" обновлено!')

        elif action == 'delete_department':
            obj = get_object_or_404(Department, id=request.POST.get('item_id'))
            obj.delete()
            messages.success(request, 'Отделение удалено.')

        elif action == 'create_equipment':
            Equipment.objects.create(
                title=request.POST.get('title'),
                manufacturer=request.POST.get('manufacturer'),
                branch_city=request.POST.get('branch_city'),
                install_year=int(request.POST.get('install_year'))
            )
            messages.success(request, 'Оборудование добавлено в реестр!')

        elif action == 'update_equipment':
            obj = get_object_or_404(Equipment, id=request.POST.get('item_id'))
            obj.title = request.POST.get('title')
            obj.manufacturer = request.POST.get('manufacturer')
            obj.branch_city = request.POST.get('branch_city')
            obj.install_year = int(request.POST.get('install_year'))
            obj.save()
            messages.success(request, f'Оборудование "{obj.title}" обновлено!')

        elif action == 'delete_equipment':
            obj = get_object_or_404(Equipment, id=request.POST.get('item_id'))
            obj.delete()
            messages.success(request, 'Оборудование удалено.')

        elif action == 'create_review':
            PatientReview.objects.create(
                author_name=request.POST.get('author_name'),
                country=request.POST.get('country'),
                rating=int(request.POST.get('rating')),
                comment=request.POST.get('comment')
            )
            messages.success(request, 'Отзыв пациента опубликован!')

        elif action == 'update_review':
            obj = get_object_or_404(PatientReview, id=request.POST.get('item_id'))
            obj.author_name = request.POST.get('author_name')
            obj.country = request.POST.get('country')
            obj.rating = int(request.POST.get('rating'))
            obj.comment = request.POST.get('comment')
            obj.save()
            messages.success(request, f'Отзыв от "{obj.author_name}" обновлён!')

        elif action == 'delete_review':
            obj = get_object_or_404(PatientReview, id=request.POST.get('item_id'))
            obj.delete()
            messages.success(request, 'Отзыв удалён.')

        elif action == 'create_request':
            ConsultationRequest.objects.create(
                patient_name=request.POST.get('patient_name'),
                phone=request.POST.get('phone'),
                branch_city=request.POST.get('branch_city'),
                problem=request.POST.get('problem')
            )
            messages.success(request, 'Заявка на консультацию зарегистрирована!')

        elif action == 'update_request':
            obj = get_object_or_404(ConsultationRequest, id=request.POST.get('item_id'))
            obj.patient_name = request.POST.get('patient_name')
            obj.phone = request.POST.get('phone')
            obj.branch_city = request.POST.get('branch_city')
            obj.problem = request.POST.get('problem')
            obj.save()
            messages.success(request, f'Заявка пациента "{obj.patient_name}" обновлена!')

        elif action == 'delete_request':
            obj = get_object_or_404(ConsultationRequest, id=request.POST.get('item_id'))
            obj.delete()
            messages.success(request, 'Заявка удалена.')

        elif action == 'create_trial':
            ClinicalTrial.objects.create(
                title=request.POST.get('title'),
                direction=request.POST.get('direction'),
                lead_doctor=request.POST.get('lead_doctor'),
                patients_limit=int(request.POST.get('patients_limit'))
            )
            messages.success(request, 'Клиническое исследование добавлено!')

        elif action == 'update_trial':
            obj = get_object_or_404(ClinicalTrial, id=request.POST.get('item_id'))
            obj.title = request.POST.get('title')
            obj.direction = request.POST.get('direction')
            obj.lead_doctor = request.POST.get('lead_doctor')
            obj.patients_limit = int(request.POST.get('patients_limit'))
            obj.save()
            messages.success(request, f'Исследование «{obj.title}» обновлено!')

        elif action == 'delete_trial':
            obj = get_object_or_404(ClinicalTrial, id=request.POST.get('item_id'))
            obj.delete()
            messages.success(request, 'Исследование удалено.')

        return redirect('custom_admin')

    return render(request, 'custom_admin.html', {
        'departments': Department.objects.all().order_by('-id'),
        'equipments': Equipment.objects.all().order_by('-id'),
        'reviews': PatientReview.objects.all().order_by('-id'),
        'requests': ConsultationRequest.objects.all().order_by('-id'),
        'trials': ClinicalTrial.objects.all().order_by('-id'),
    })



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

