# blog/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # ------------------------------------------------------------------
    # CRUD for Post
    # ------------------------------------------------------------------
    path("", views.post_list, name="post_list"),                     # list view
    path("new/", views.post_create, name="post_create"),           # create view
    path("<int:pk>/", views.post_detail, name="post_detail"),       # detail view
    path("<int:pk>/edit/", views.post_edit, name="post_edit"),      # edit view
    path("<int:pk>/delete/", views.post_delete, name="post_delete"),# delete view

    # ------------------------------------------------------------------
    # TinyMCE helpers
    # ------------------------------------------------------------------
    path("success/", views.post_success, name="post_success"),     # optional success page
    path("upload-image/", views.upload_image, name="upload_image"),# image upload endpoint
]