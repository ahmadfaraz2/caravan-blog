from django.urls import path
from . import views

urlpatterns = [
    path("new/", views.post_create, name="post_create"),
    path("success/", views.post_success, name="post_success"),
    path("upload-image/", views.upload_image, name="upload_image"),
    path("", views.post_list, name="post_list"),
    path("<int:pk>/", views.post_detail, name="post_detail"),  
]