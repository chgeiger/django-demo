from django.http import HttpResponse
from .models import Person

def person_list(request):
    persons = Person.objects.all()
    return HttpResponse(
        "<br>".join(p.name for p in persons)
    )

def hello(request):
    return HttpResponse("Hallo Django")
