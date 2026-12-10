from django.shortcuts import render, redirect
from .forms import RegisterForm
from django.contrib.auth.views import LoginView
import logging
from django.utils import timezone
from .models import SecurityEvent

# Create your views here.

logger = logging.getLogger("security")

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})

class CustomLoginView(LoginView):

    def form_invalid(self, form):
        attempts = self.request.session.get('failed_attempts', 0)
        self.request.session['failed_attempts'] = attempts + 1

        return super().form_invalid(form)

    def form_valid(self, form):
        self.request.session['failed_attempts'] = 0
        # Flaw 5 — A09: Security Logging and Monitoring Failures (Missing Security Audit Logs)
        # A09 - THE FIX
        # SecurityEvent.objects.create(
        #     username=form.get_user().username,
        #     event_type="Successful Login",
        #     ip_address=self.request.META.get('REMOTE_ADDR')
        # )

        return super().form_valid(form)