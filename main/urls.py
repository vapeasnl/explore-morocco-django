from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('destinations/', views.destinations, name='destinations'),
    path('destinations/<str:city>/', views.city_detail, name='city_detail'),
    path('culture/', views.culture, name='culture'),
    path('culture/music/', views.culture_music, name='culture_music'),
    path('culture/music/<str:genre>/', views.culture_music_detail, name='culture_music_detail'),
    path('culture/cuisine/', views.culture_cuisine, name='culture_cuisine'),
    path('culture/cuisine/<str:dish>/', views.culture_cuisine_detail, name='culture_cuisine_detail'),
    path('culture/tradition/', views.culture_tradition, name='culture_tradition'),
    path('culture/tradition/<str:theme>/', views.culture_tradition_detail, name='culture_tradition_detail'),
    path('culture/clothing/', views.culture_clothing, name='culture_clothing'),
    path('culture/clothing/<str:item>/', views.culture_clothing_detail, name='culture_clothing_detail'),
    path('gallery/', views.gallery, name='gallery'),
    path('gallery/add/', views.add_photo, name='add_photo'),
    path('gallery/<int:photo_id>/edit/', views.edit_photo, name='edit_photo'),
    path('gallery/<int:photo_id>/delete/', views.delete_photo, name='delete_photo'),
    path('contact/', views.contact, name='contact'),
]
