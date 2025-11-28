from django.urls import path
from.views import say_pizza
from.views import say_ghormehsabzi

urlpatterns = [
    path('pizza/' , say_pizza),
    path('ghormehsabzi/' , say_ghormehsabzi),

]
