from django.contrib import admin
from django.urls import path
from core.views import hello, person_list, person_create

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", hello),
    path("persons/", person_list),
    path("persons/new/", person_create),

]
