from django.contrib import admin
from django.urls import path
from core.views import hello, person_list, person_create, person_edit, person_delete, person_detail

urlpatterns = [
    path("admin/", admin.site.urls),
path("", hello, name="home"),
    path("persons/", person_list, name="person_list"),
    path("persons/new/", person_create, name="person_create"),
    path("persons/<int:person_id>/edit/", person_edit, name="person_edit"),
    path("persons/<int:person_id>/delete/", person_delete, name="person_delete"),
    path("persons/<int:person_id>/", person_detail, name="person_detail"),
]
