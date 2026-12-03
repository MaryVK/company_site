from django.shortcuts import render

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
