from django.urls import path

from . import views

app_name = "reports"

urlpatterns = [
    path("", views.my_reports, name="mine"),
    path("manage/", views.admin_report_list, name="admin_list"),
    path("manage/<int:pk>/", views.admin_report_review, name="admin_review"),
    path("place/<int:place_id>/new/", views.report_create, name="create"),
    path("<int:pk>/edit/", views.report_update, name="update"),
    path("<int:pk>/delete/", views.report_delete, name="delete"),
]
