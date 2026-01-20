from django.shortcuts import render, redirect
from .models import Person



def hello(request):
    return HttpResponse("Hallo Django")

def person_list(request):
    persons = Person.objects.all()
    return render(request, "core/person_list.html", {
        "persons": persons
    })

def person_create(request):
    error = None
    
    if request.method == "POST":
        name = request.POST.get("name").strip()
        
        if not name:
            error = "Name darf nicht leer sein"
        else:
            Person.objects.create(name=name)
            return redirect("/persons/")

    return render(request, "core/person_form.html", {
        "error": error
    })
