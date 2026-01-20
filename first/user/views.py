from django.shortcuts import render

# Create your views here.
def home(request):
    username = "Bishal"
    return render(request, 'homepage.html', {'username': username})

def login(request):
    return render(request, 'login.html')

def register(request):
    return render(request, 'register.html')

def layout(request):
    return render(request, 'layout.html')
