from django.http import HttpResponse
from django.shortcuts import redirect
from django.views.decorators.csrf import csrf_exempt
from .models import Person

def person_list(request):
    persons = Person.objects.all()
    return HttpResponse(
        "<br>".join(p.name for p in persons)
    )

def hello(request):
    return HttpResponse("Hallo Django")

@csrf_exempt
def person_create(request):
    if request.method == "POST":
        name = request.POST.get("name")
        if name:
            Person.objects.create(name=name)
            return redirect("/persons/")

    return HttpResponse("""
        <h1>Neue Person</h1>
        <form method="post">
            <input type="text" name="name" placeholder="Name">
            <button type="submit">Speichern</button>
        </form>
    """)