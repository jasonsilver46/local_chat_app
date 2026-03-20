from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_view, name='login_view'),
    path('register/', views.register_view, name='register_view'),
    path('logout/', views.logout_view, name='logout_view'),
    path('rooms/', views.room_list, name='room_list'),
    path('room/<slug:slug>/', views.room_detail, name='room_detail'),
    path('create-room/', views.create_room, name='create_room'),
    path('create-private-chat/', views.create_private_chat, name='create_private_chat'),
    path('upload-file/', views.upload_file, name='upload_file'),
    path('api/messages/<slug:slug>/', views.get_messages, name='get_messages'),
]
