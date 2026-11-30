from django.urls import path

from . import views

app_name = "reviews"

urlpatterns = [
    path("", views.my_reviews, name="mine"),
    path("place/<int:place_id>/new/", views.review_create, name="create"),
    path("<int:pk>/edit/", views.review_update, name="update"),
    path("<int:pk>/delete/", views.review_delete, name="delete"),
]
