from django.shortcuts import render

# Create your views here.

def esewa(request):
    return render(request, 'esewa.html')

def khalti(request):
    return render(request, 'khalti.html')
