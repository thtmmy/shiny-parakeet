from django.db import models
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.db.models.signals import pre_save, post_save
from django.db import models
import re
from decimal import Decimal


class Deposit(models.Model):
    user = models.OneToOneField(User, null=True, blank=True, on_delete=models.CASCADE)
    name = models.CharField(max_length=200, null=True)

    portfolio_value = models.CharField(max_length=200, default="0.00")
    investments = models.CharField(max_length=200, default="0.00")
    crypto_holdings = models.CharField(max_length=200, default="0.00")
    tesla_vehicles = models.CharField(max_length=200, default="0.00")

    currency = models.CharField(max_length=200, default="$")

    # NEW FIELD
    total_balance = models.CharField(max_length=200, default="0.00", blank=True)

    def clean_amount(self, value):
        """
        Converts values like:
        '$1,200'
        '5000'
        '2,000.50 USD'
        into Decimal numbers
        """
        value = re.sub(r"[^\d.]", "", str(value))

        if value == "":
            return Decimal("0.00")

        return Decimal(value)

    def save(self, *args, **kwargs):
        total = (
            self.clean_amount(self.portfolio_value) +
            self.clean_amount(self.investments) +
            self.clean_amount(self.crypto_holdings) +
            self.clean_amount(self.tesla_vehicles)
        )

        self.total_balance = f"{total:,.2f}"

        super().save(*args, **kwargs)

    def __str__(self):
        return str(self.name)


class Transaction(models.Model):

    class Meta:
        verbose_name = 'Transaction'
        verbose_name_plural = 'Transaction'

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    name = models.CharField(max_length=200, null=True)

    transaction = models.CharField(max_length=250, null=True, blank=True)

    # BANK TRANSFER
    bank = models.CharField(max_length=254, null=True, blank=True)
    accountnumber = models.CharField(max_length=254, null=True, blank=True)
    swift = models.CharField(max_length=254, null=True, blank=True)

    # BITCOIN
    btc_address = models.CharField(max_length=500, null=True, blank=True)

    # USDT
    usdt_address = models.CharField(max_length=500, null=True, blank=True)

    amount = models.CharField(
        max_length=250,
        null=True,
        blank=True,
        default="$10"
    )

    charge = models.CharField(
        max_length=250,
        null=True,
        blank=True,
        default="pending"
    )

    status = models.CharField(max_length=250, null=True, blank=True, default="Pending...")

    time = models.CharField(max_length=500, null=True, blank=True)

    def __str__(self):
        return str(self.name)
    
class Wallet(models.Model):
    user = models.OneToOneField(User, null=True, blank=True, on_delete=models.CASCADE)

    name = models.CharField(
        max_length=200,
        null=True,
    )

    # BITCOIN
    bitcoin = models.CharField(
        max_length=500,
        null=True,
        blank=True,
        default="Generating..."
    )

    # USDT
    usdt = models.CharField(
        max_length=500,
        null=True,
        blank=True,
        default="Generating..."
    )

    # BANK TRANSFER
    account_name = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        default="Generating..."
    )

    bank_name = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        default="Generating..."
    )

    account_number = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        default="Generating..."
    )

    routing_number = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        default="Generating..."
    )

    swift_code = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        default="Generating..."
    )

    iban = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        default="Generating..."
    )

    bank_address = models.CharField(
        max_length=500,
        null=True,
        blank=True,
        default="Generating..."
    )

    reference = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        default="Generating..."
    )
    def __str__(self):
        return str(self.name)
    

class Customer (models.Model):
    user = models.OneToOneField (User, null = True, blank = True, on_delete = models.CASCADE)
    name = models.CharField (max_length = 200,  null = True)
    email = models.CharField (max_length = 200, null = True)
    phone_number = models.CharField (max_length = 200, null = True)
    country = models.CharField (max_length = 200, null = True)
    gender = models.CharField (max_length = 200, null = True)
    profile_pic = models.ImageField (default = "avater.png", null = True, blank = True)

    def __str__(self):
        return str(self.name)
    

class Kyc(models.Model):

    DOCUMENT_TYPES = [
        ("passport", "Passport"),
        ("national_id", "National ID"),
        ("drivers_license", "Driver's License"),
    ]

    customer = models.OneToOneField(Customer, on_delete=models.CASCADE, related_name="kyc")

    # Personal Information
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.CharField(max_length=100)
    nationality = models.CharField(max_length=100)

    # Document Info
    document_type = models.CharField(max_length=30, choices=DOCUMENT_TYPES)
    document_number = models.CharField(max_length=100)
    document_expiry_date = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=30)

    # Address Info
    address_line_1 = models.CharField(max_length=255)
    address_line_2 = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=100)
    state_province = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100)

    # Uploaded Documents
    document_front = models.ImageField(upload_to="kyc/documents/")
    document_back = models.ImageField(upload_to="kyc/documents/")
    selfie = models.ImageField(upload_to="kyc/selfies/")

    # Status (optional but recommended)
    is_verified = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"KYC - {self.first_name} {self.last_name}"
    

class Pin (models.Model):
    user = models.OneToOneField (User, null = True, blank = True, on_delete = models.CASCADE)
    name = models.CharField (max_length = 200,  null = True)
    pin = models.CharField (max_length = 200, null = True, default = "1991")


    def __str__(self):
        return str(self.name)