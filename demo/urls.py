from django.contrib import admin
from django.urls import path
from core.views import hello, person_list

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", hello),
    path("persons/", person_list),
]
