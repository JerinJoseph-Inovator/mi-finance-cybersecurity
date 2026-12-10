from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class RegisterForm(UserCreationForm):
    iban = forms.CharField(max_length=34)

    class Meta:
        model = User
        fields = ['username', 'iban', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)

        # A02 - VULNERABLE IMPLEMENTATION
        # IBAN remains plaintext.

        # A02 - THE FIX
        # from .encryption import encrypt_iban
        # user.iban = encrypt_iban(user.iban)

        if commit:
            user.save()

        return user