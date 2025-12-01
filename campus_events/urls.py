from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    # USERS (authentification)
    path("users/", include("users.urls", namespace="users")),

    # EVENTS
    path("events/", include("events.urls", namespace="events")),

    # Accueil = liste des événements
    path("", include("events.urls", namespace="events")),
]
