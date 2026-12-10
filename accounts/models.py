from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    # A02 - VULNERABLE IMPLEMENTATION
    # IBAN is stored as plaintext.
    iban = models.CharField(max_length=255)

    # A02 - SECURE FIX
    # Encryption implementation will go here.

    @property
    def display_iban(self):

        # A02 - VULNERABLE IMPLEMENTATION
        # Return the plaintext IBAN directly.
        return self.iban

        # A02 - The FIX
        # from .encryption import decrypt_iban
        # return decrypt_iban(self.iban)

class SecurityEvent(models.Model):
    username = models.CharField(max_length=150)
    event_type = models.CharField(max_length=100)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.username} - {self.event_type}"