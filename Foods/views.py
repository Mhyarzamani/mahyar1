from django.shortcuts import render
from django.http import HttpResponse


def say_pizza(request):
    
    return HttpResponse ('i like pizza')

def say_ghormehsabzi(request):
    
    return HttpResponse ('i like ghormehsabzi')    


