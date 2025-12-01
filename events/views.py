import io
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponse, HttpResponseForbidden
from django.urls import reverse
from django.contrib import messages
from django.utils.timezone import localtime

from .models import Event, Registration, Category
from .forms import EventForm

# Listing - allow optional filtering by category via ?cat=
def event_list(request):
    cat_id = request.GET.get("cat")
    qs = Event.objects.filter(validated=True)
    if cat_id:
        qs = qs.filter(category_id=cat_id)
    events = qs.order_by("date")
    return render(request, "events/event_list.html", {"events": events})

def event_detail(request, id):
    event = get_object_or_404(Event, id=id)
    # show detail: if not validated, restrict who can view
    if not event.validated and not (request.user.is_authenticated and (request.user == event.organizer or request.user.is_staff)):
        return HttpResponseForbidden("Cet événement n'est pas disponible.")
    return render(request, "events/event_detail.html", {"event": event})

@login_required
def event_create(request):
    if request.method == "POST":
        form = EventForm(request.POST)
        if form.is_valid():
            ev = form.save(commit=False)
            ev.organizer = request.user
            ev.validated = False
            ev.save()
            messages.success(request, "Événement créé et en attente de validation.")
            return redirect("events:event_detail", id=ev.id)
    else:
        form = EventForm()
    return render(request, "events/event_form.html", {"form": form, "create": True})

@login_required
def event_edit(request, id):
    ev = get_object_or_404(Event, id=id)
    if request.user != ev.organizer and not request.user.is_staff:
        return HttpResponseForbidden("Vous ne pouvez pas modifier cet événement.")
    if request.method == "POST":
        form = EventForm(request.POST, instance=ev)
        if form.is_valid():
            form.save()
            messages.success(request, "Événement modifié (re-vérifié par admin).")
            return redirect("events:event_detail", id=ev.id)
    else:
        form = EventForm(instance=ev)
    return render(request, "events/event_form.html", {"form": form, "edit": True})

@login_required
def event_delete(request, id):
    ev = get_object_or_404(Event, id=id)
    if request.user != ev.organizer and not request.user.is_staff:
        return HttpResponseForbidden("Vous ne pouvez pas supprimer cet événement.")
    if request.method == "POST":
        ev.delete()
        messages.success(request, "Événement supprimé.")
        return redirect("events:event_list")
    # simple GET -> confirm page (can reuse a basic template)
    return render(request, "events/event_confirm_delete.html", {"event": ev})

@staff_member_required
def event_validate(request, id):
    ev = get_object_or_404(Event, id=id)
    ev.validated = True
    ev.save()
    messages.success(request, "Événement validé.")
    return redirect("events:event_detail", id=ev.id)

@login_required
def event_register(request, id):
    ev = get_object_or_404(Event, id=id)
    if not ev.validated:
        messages.error(request, "Impossible de s'inscrire à un événement non validé.")
        return redirect("events:event_detail", id=id)
    Registration.objects.get_or_create(event=ev, user=request.user)
    messages.success(request, "Inscription enregistrée.")
    return redirect("events:event_detail", id=id)

@login_required
def event_unregister(request, id):
    ev = get_object_or_404(Event, id=id)
    reg = Registration.objects.filter(event=ev, user=request.user).first()
    if reg:
        reg.delete()
        messages.success(request, "Désinscription effectuée.")
    else:
        messages.warning(request, "Vous n'êtes pas inscrit à cet événement.")
    return redirect("events:event_detail", id=id)

@login_required
def event_participants(request, id):
    ev = get_object_or_404(Event, id=id)
    if request.user != ev.organizer and not request.user.is_staff:
        return HttpResponseForbidden("Non autorisé.")
    participants = ev.registrations.select_related("user").all()
    return render(request, "events/participants.html", {"event": ev, "participants": participants})

@login_required
def dashboard(request):
    my_events = Event.objects.filter(organizer=request.user)
    my_registrations = Registration.objects.filter(user=request.user).select_related("event")
    return render(request, 'events/dashboard.html', {'my_registrations': my_registrations})
    

