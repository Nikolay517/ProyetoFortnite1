from django.shortcuts import render,HttpResponse

def home(request):
    return render(request,"core/home.html")

def QuienesSomos(request):
    return render(request,"core/QuienesSomos.html")

# Create your views here.
