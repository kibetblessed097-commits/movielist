from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

# HOME  
def home_view(request):
    return render(request, 'home.html')

# LIST  
def list_view(request):
    return render(request, 'list.html')


def detail_view(request):
    return render(request, 'detail.html')