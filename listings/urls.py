from django.urls import path
from . import views
urlpatterns = [
    path('', views.home_page, name='home'),
    path('detail_band/<int:id>', views.detail_band, name='detail'),
    path('contacter/', views.contacter, name='contact'),
    path('create_band/', views.band_create, name='b_create'),
    path('update/<int:id>', views.band_update, name='b_update'),
    path('delete_band/<int:id>', views.band_delete, name='delete'),
    path('listings/', views.liste_listings, name='listings'),

]
