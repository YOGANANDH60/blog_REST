from django.contrib import admin
from django.urls import path
from blog import views

urlpatterns = [
    path('post', views.post.as_view()),
    path('post/<str:title>', views.SinglePost.as_view()),
    path('userpost/<str:username>', views.UserPost.as_view()),
    path('mypost/<int:pk>', views.UserSinglePost.as_view()),
]