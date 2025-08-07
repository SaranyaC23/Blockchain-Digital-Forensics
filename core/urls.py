# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),

    # Optional if you’re expanding sections later
    path('what-we-do/', views.what_we_do_view, name='what_we_do'),
    path('what-we-do/<int:pk>/', views.what_we_do_detail_view, name='what_we_do_detail'),
    path('offerings/', views.offering_list_view, name='offering_list'),
    path('offerings/<int:type_id>/', views.offering_items_view, name='offering_items'),
    path('offerings/<int:type_id>/create/', views.offering_create_view, name='offering_create'),
    path('offerings/item/<int:id>/edit/', views.offering_update_view, name='offering_update'),
    path('offerings/item/<int:id>/delete/', views.offering_delete_view, name='offering_delete'),
]