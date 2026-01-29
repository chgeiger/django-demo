from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Person

from .forms import PersonForm



def hello(request):
    return HttpResponse("Hallo Django")

from .models import Person, Role

def person_list(request):
    role_id = request.GET.get("role")

    persons = Person.objects.all()
    roles = Role.objects.all()

    if role_id:
        persons = persons.filter(role_id=role_id)

    return render(request, "core/person_list.html", {
        "persons": persons,
        "roles": roles,
        "selected_role": role_id,
    })


def person_create(request):
    if request.method == "POST":
        form = PersonForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("person_list")
    else:
        form = PersonForm()

    return render(request, "core/person_form.html", {
        "form": form
    })

def person_edit(request, person_id):
    person = get_object_or_404(Person, id=person_id)

    if request.method == "POST":
        form = PersonForm(request.POST, instance=person)
        if form.is_valid():
            form.save()
            return redirect("person_list")
    else:
        form = PersonForm(instance=person)

    return render(request, "core/person_form.html", {
        "form": form
    })

def person_delete(request, person_id):
    person = get_object_or_404(Person, id=person_id)

    if request.method == "POST":
        person.delete()
        return redirect("person_list")

    return render(request, "core/person_delete.html", {
        "person": person
    })

def person_detail(request, person_id):
    person = get_object_or_404(Person, id=person_id)
    return render(request, "core/person_detail.html", {
        "person": person
    })
