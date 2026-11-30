from django.urls import path

from . import views

app_name = "planner"

urlpatterns = [
    path("", views.entry_list, name="list"),
    path("new/", views.entry_create, name="create"),
    path("all/", views.admin_entry_list, name="admin_list"),
    path("<int:pk>/", views.entry_detail, name="detail"),
    path("<int:pk>/edit/", views.entry_update, name="update"),
    path("<int:pk>/delete/", views.entry_delete, name="delete"),
    path("<int:pk>/choose/<int:place_id>/", views.choose_place, name="choose_place"),
    path("<int:pk>/clear-place/", views.clear_place, name="clear_place"),
    path("<int:pk>/status/", views.set_status, name="set_status"),
]
