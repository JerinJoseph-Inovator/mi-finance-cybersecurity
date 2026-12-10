from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from expenses.models import Expense
from datetime import date
from decimal import Decimal

User = get_user_model()


class Command(BaseCommand):
    help = "Create Alice and Bob with sample expenses"

    def handle(self, *args, **kwargs):

        # Create Alice
        alice, created = User.objects.get_or_create(
            username="alice",
            defaults={
                "iban": "FI2112345600000785"
            }
        )
        alice.set_password("redqueen")
        alice.iban = "FI2112345600000785"
        alice.save()

        # Create Bob
        bob, created = User.objects.get_or_create(
            username="bob",
            defaults={
                "iban": "FI5512345600001234"
            }
        )
        bob.set_password("squarepants")
        bob.iban = "FI5512345600001234"
        bob.save()

        # Sample expenses
        expenses = [
            (alice, "Grocery shopping", "65.50", "Food"),
            (alice, "Monthly bus pass", "45.00", "Transport"),
            (alice, "Netflix subscription", "12.99", "Entertainment"),
            (bob, "Pizza night", "22.50", "Food"),
            (bob, "Gaming subscription", "15.00", "Entertainment"),
            (bob, "New shoes", "79.90", "Shopping"),
        ]

        for user, description, amount, category in expenses:
            Expense.objects.get_or_create(
                user=user,
                description=description,
                defaults={
                    "amount": Decimal(amount),
                    "category": category,
                    "date": date.today()
                }
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Alice, Bob and their demo expenses are ready!"
            )
        )