

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.core.mail import send_mail
from django.conf import settings
from .models import Contact, Feedback
from .forms import CustomUserCreationForm, ContactForm, FeedbackForm



def signup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('contact_list')
    else:
        form = CustomUserCreationForm()
    return render(request, 'signup.html', {'form': form})

class UserLoginView(LoginView):
    template_name = 'login.html'
    redirect_authenticated_user = True

class UserLogoutView(LogoutView):
    next_page = 'login'

@login_required
def contact_list_view(request):
    contacts = Contact.objects.filter(user=request.user).order_by('name')
    return render(request, 'contact_list.html', {'contacts': contacts})

@login_required
def contact_form_view(request, pk=None):
    if pk:
        contact = get_object_or_404(Contact, pk=pk, user=request.user)
    else:
        contact = None

    if request.method == 'POST':
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            new_contact = form.save(commit=False)
            if not pk:
                new_contact.user = request.user
            new_contact.save()
            
            if not pk:
                subject = 'New Contact Added!'
                message = f'A new contact, "{new_contact.name}", has been added by {request.user.username}.'
                admin_email = 'admin_email@example.com'
                send_mail(
                    subject,
                    message,
                    settings.EMAIL_HOST_USER,
                    [admin_email],
                    fail_silently=False,
                )
            
            return redirect('contact_list')
    else:
        form = ContactForm(instance=contact)
    
    context = {
        'form': form,
        'contact': contact
    }
    return render(request, 'contact_form.html', context)

@login_required
def delete_contact_view(request, pk):
    contact = get_object_or_404(Contact, pk=pk, user=request.user)
    if request.method == 'POST':
        contact.delete()
    return redirect('contact_list')

def feedback_view(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save()
            
            subject = 'New Feedback Submission'
            message = f'From: {feedback.sender_email}\n\nMessage:\n{feedback.message}'
            admin_email = 'admin_email@example.com'
            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                [admin_email],
                fail_silently=False,
            )
            
            return redirect('contact_list')
    else:
        form = FeedbackForm()
    return render(request, 'feedback_form.html', {'form': form})