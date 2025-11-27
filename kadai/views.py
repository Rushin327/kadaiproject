from django.shortcuts import render, redirect, get_object_or_404
from .models import Event
from .forms import EventForm
from datetime import date
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.contrib.auth.decorators import login_required

@login_required
def event_list(request):
    today = date.today()
    past_events = Event.objects.filter(date__lt=today).order_by('date')
    upcoming_events = Event.objects.filter(date__gte=today).order_by('date')
    return render(request, 'event_list.html', {
        'upcoming_events': upcoming_events,
        'past_events': past_events
    })

@login_required
def event_add(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('event_list')
    else:
        form = EventForm()
    return render(request, 'event_form.html', {'form': form})

@login_required
def event_edit(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect('event_list')
    else:
        form = EventForm(instance=event)
    return render(request, 'event_form.html', {'form': form})

@login_required
def event_delete(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    event.delete()
    return redirect('event_list')

def signup(request):
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]
        User.objects.create(
            username=email,
            email=email,
            password=make_password(password)
        )
        return redirect("login")
    return render(request, "signup.html")


from django.core.mail import send_mail
from django.shortcuts import render, redirect
from .forms import ContactForm
from django.conf import settings

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            send_mail(
                subject=f"お問い合わせ: {name}",
                message=message,
                from_email=email,               # ユーザーのメールアドレス
                recipient_list=[settings.DEFAULT_FROM_EMAIL],  # 受信者
            )
            return render(request, 'contact_success.html')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})


from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            send_mail(
                subject=f"お問い合わせ: {name}",
                message=message,
                from_email=email,
                recipient_list=[settings.DEFAULT_FROM_EMAIL],
            )
            return render(request, 'contact_success.html')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})
