from django.shortcuts import render
from .models import catogory, products
# Create your views here.
def home(request):
    data = products.objects.all()
    return render(request, 'home.html', {'data': data})