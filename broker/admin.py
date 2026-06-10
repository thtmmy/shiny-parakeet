from django.contrib import admin

# Register your models here.
from .models import *


admin.site.register (Deposit)
admin.site.register (Transaction)
admin.site.register (Wallet)
admin.site.register (Customer)
admin.site.register (Kyc)
admin.site.register (Pin)