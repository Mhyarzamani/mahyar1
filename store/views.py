
from django.shortcuts import render
from django.http import HttpResponse
from .models import Product
from django.db.models import Q
from django.db.models import F

def show_data(request):
    Queryset = Product.objects.order_by('unit_price')  
    list(Queryset)
    
    return render (request , 'hello.html' )
