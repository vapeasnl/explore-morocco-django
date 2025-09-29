from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Event
from .forms import EventForm

def is_admin(user):
	return user.is_superuser or user.is_staff

def event_list(request):
	events = Event.objects.all().order_by('-date')
	return render(request, 'events/event_list.html', {'events': events})

@login_required
@user_passes_test(is_admin)
def event_create(request):
	if request.method == 'POST':
		form = EventForm(request.POST)
		if form.is_valid():
			event = form.save(commit=False)
			event.created_by = request.user
			event.save()
			return redirect('event_list')
	else:
		form = EventForm()
	return render(request, 'events/event_form.html', {'form': form, 'action': 'Add'})

@login_required
@user_passes_test(is_admin)
def event_edit(request, pk):
	event = get_object_or_404(Event, pk=pk)
	if request.method == 'POST':
		form = EventForm(request.POST, instance=event)
		if form.is_valid():
			form.save()
			return redirect('event_list')
	else:
		form = EventForm(instance=event)
	return render(request, 'events/event_form.html', {'form': form, 'action': 'Edit'})

@login_required
@user_passes_test(is_admin)
def event_delete(request, pk):
	event = get_object_or_404(Event, pk=pk)
	if request.method == 'POST':
		event.delete()
		return redirect('event_list')
	return render(request, 'events/event_confirm_delete.html', {'event': event})
from django.shortcuts import render

# Create your views here.
