from django.shortcuts import render

def diagnostics(request):
    return render(request, 'diagnostics.html', {
        'active_page': 'diagnostics',
        'current_path': request.path
    })