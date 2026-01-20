from django.contrib import admin
from django.urls import path
from core.views import hello, person_list, person_create, person_edit, person_delete

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", hello),
    path("persons/", person_list),
    path("persons/new/", person_create),
    path("persons/<int:person_id>/edit/", person_edit),
    path("persons/<int:person_id>/delete/", person_delete),
]
