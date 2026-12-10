from django.core.management.base import BaseCommand
from cryptography.fernet import Fernet
from pathlib import Path


class Command(BaseCommand):
    help = "Generate a Fernet encryption key"

    def handle(self, *args, **kwargs):
        key_directory = Path.home() / ".config/mi-finance"
        key_directory.mkdir(parents=True, exist_ok=True)

        key_path = key_directory / "fernet.key"

        if key_path.exists():
            self.stdout.write(
                self.style.WARNING("Encryption key already exists. No changes made.")
            )
            return

        key = Fernet.generate_key()
        key_path.write_bytes(key)

        key_directory.chmod(0o700)
        key_path.chmod(0o600)

        self.stdout.write(
            self.style.SUCCESS("Encryption key generated successfully.")
        )