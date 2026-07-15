from django.urls import path
from .views import HeroList, HeroDetail

urlpatterns = [
    path("heroes/", HeroList.as_view(), name="hero_list"),
    path("heroes/<int:pk>/", HeroDetail.as_view(), name="hero_detail"),
]
