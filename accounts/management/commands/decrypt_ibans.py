from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from accounts.encryption import decrypt_iban, is_encrypted


class Command(BaseCommand):
    help = "Decrypt encrypted IBANs stored in the database"

    def handle(self, *args, **kwargs):
        User = get_user_model()
        processed = 0

        for user in User.objects.all():

            if not is_encrypted(user.iban):
                continue

            user.iban = decrypt_iban(user.iban)
            user.save(update_fields=["iban"])
            processed += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Decryption complete. {processed} IBAN(s) decrypted."
            )
        )