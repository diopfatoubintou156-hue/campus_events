from django.urls import path
from . import views

app_name = "events"

urlpatterns = [
    path("", views.event_list, name="event_list"),
    path("create/", views.event_create, name="event_create"),
    path("<int:id>/", views.event_detail, name="event_detail"),
    path("<int:id>/edit/", views.event_edit, name="event_edit"),
    path("<int:id>/delete/", views.event_delete, name="event_delete"),
    path("<int:id>/validate/", views.event_validate, name="event_validate"),
    path("<int:id>/register/", views.event_register, name="event_register"),
    path("<int:id>/unregister/", views.event_unregister, name="event_unregister"),
    path("<int:id>/participants/", views.event_participants, name="event_participants"),
    path("dashboard/", views.dashboard, name="dashboard"),
]
