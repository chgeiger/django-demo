from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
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
            return redirect("person_list")

    return render(request, "core/person_form.html", {
        "error": error
    })

def person_edit(request, person_id):
    person = get_object_or_404(Person, id=person_id)
    error = None

    if request.method == "POST":
        name = request.POST.get("name", "").strip()

        if not name:
            error = "Name darf nicht leer sein"
        else:
            person.name = name
            person.save()
            return redirect("person_list")

    return render(request, "core/person_form.html", {
        "person": person,
        "error": error
    })

def person_delete(request, person_id):
    person = get_object_or_404(Person, id=person_id)

    if request.method == "POST":
        person.delete()
        return redirect("person_list")

    return render(request, "core/person_delete.html", {
        "person": person
    })