from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate, get_user_model
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.template.loader import render_to_string
from django.contrib.sites.shortcuts import get_current_site
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import EmailMessage
from django.db.models.query_utils import Q
from .forms import UserRegistrationForm, UserLoginForm, SetPasswordForm, PasswordResetForm
from .decorators import user_not_authenticated
from .tokens import account_activation_token
from .models import *
from .forms import *
from django.http import HttpResponse

def index(request):
    context = {}
    return render (request, "broker/index.html", context)


def two(request):
    context = {}
    return render (request, "broker/2.html", context)

def three(request):
    context = {}
    return render (request, "broker/3.html", context)


def four(request):
    context = {}
    return render (request, "broker/4.html", context)

def nine(request):
    context = {}
    return render (request, "broker/9.html", context)

def onethree(request):
    context = {}
    return render (request, "broker/13.html", context)

def onefour(request):
    context = {}
    return render (request, "broker/14.html", context)

def onefive(request):
    context = {}
    return render (request, "broker/15.html", context)

def twooneeight(request):
    context = {}
    return render (request, "broker/218.html", context)

def about(request):
    context = {}
    return render (request, "broker/about.html", context)


def buy(request):
    context = {}
    return render (request, "broker/buy.html", context)

def cars(request):
    context = {}
    return render (request, "broker/cars.html", context)

def contact(request):
    context = {}
    return render (request, "broker/contact.html", context)

@login_required (login_url = "login")
def dashboard(request):
    context = {}
    return render (request, "broker/dashboard.html", context)

@login_required (login_url = "login")
def deposit(request):
    context = {}
    return render (request, "broker/deposit.html", context)

def forgot_password(request):
    context = {}
    return render (request, "broker/forgot_password.html", context)

def help_center(request):
    context = {}
    return render (request, "broker/help_center.html", context)

@login_required (login_url = "login")
def history(request):
    transaction = Transaction.objects.filter(
        user=request.user
    ).order_by('-time')

    context = {
        'transaction': transaction
    }
    return render (request, "broker/history.html", context)

@login_required (login_url = "login")
def investment(request):
    context = {}
    return render (request, "broker/investment.html", context)

@login_required (login_url = "login")
def investments(request):
    context = {}
    return render (request, "broker/investments.html", context)

@login_required(login_url="login")
def kyc(request):

    customer = Customer.objects.get(user=request.user)

    kyc_instance, created = Kyc.objects.get_or_create(customer=customer)

    if request.method == "POST":
        form = KycForm(request.POST, request.FILES, instance=kyc_instance)

        if form.is_valid():
            form.save()

            messages.success(request, "KYC submitted successfully!")
            return redirect("kyc")

        else:
            messages.error(request, "Please correct the errors below.")

    else:
        form = KycForm(instance=kyc_instance)

    return render(request, "broker/kyc.html", {"form": form})


@user_not_authenticated
def custom_login(request):
    if request.method == "POST":
        form = UserLoginForm(request=request, data=request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"],
            )
            if user is not None:
                login(request, user)
                messages.success(request, f"Hello <b>{user.username}</b>! You have been logged in")
                return redirect("dashboard")

        else:
            for key, error in list(form.errors.items()):
                if key == 'captcha' and error[0] == 'This field is required.':
                    messages.error(request, "You must pass the reCAPTCHA test")
                    continue
                
                messages.error(request, error) 

    form = UserLoginForm()

    return render(
        request=request,
        template_name="broker/login.html",
        context={"form": form}
        )

@login_required
def custom_logout(request):
    logout(request)
    messages.info(request, "Logged out successfully!")
    return redirect("dashboard")

@login_required (login_url = "login")
def portfolio(request):
    context = {}
    return render (request, "broker/portfolio.html", context)


def privacy(request):
    context = {}
    return render (request, "broker/privacy.html", context)

@login_required (login_url = "login")
def pin(request):
    context = {}
    return render (request, "broker/pin.html", context)

@login_required (login_url = "login")
def profile(request):
    customer, created = Customer.objects.get_or_create(user=request.user)

    form = CustomerForm(instance=customer)

    if request.method == "POST":
        form = CustomerForm(request.POST, request.FILES, instance=customer)

        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect("profile")

    return render(request, "broker/profile.html", {"form": form, "customer": customer})


@login_required (login_url = "login")
def wallet(request):
    context = {}
    return render (request, "broker/wallet.html", context)

@user_not_authenticated
def register(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=True)
            user.is_active = True
            user.save()
            # Email activation removed
            return redirect('login')
        else:
            for error in list(form.errors.values()):
                messages.error(request, error)
    else:
        form = UserRegistrationForm()

    return render(
        request=request,
        template_name="broker/register.html",
        context={"form": form}
    )

@login_required (login_url = "login")
def support(request):
    context = {}
    return render (request, "broker/support.html", context)

@login_required (login_url = "login")
def crypto(request):
    context = {}
    return render (request, "broker/crypto.html", context)


@login_required (login_url = "login")
def bitcoin(request):
    user = request.user

    transaction = user.transaction_set.all()

    if request.method == 'POST':
        data = request.POST
        name = request.POST.get('name')
        bank = request.POST.get('bank')
        accountnumber = request.POST.get('accountnumber')
        swift = request.POST.get('swift')
        btc_address = request.POST.get('btc_address')
        usdt_address = request.POST.get('usdt_address')
        amount = request.POST.get('amount')
        charge = request.POST.get('charge')
        status = request.POST.get('status')
        time = request.POST.get('time')


        transaction, created = Transaction.objects.get_or_create(
            user=user,
            name=name,
            bank=bank,
            accountnumber=accountnumber,
            swift=swift,
            amount=amount,
            charge=charge,
            status=status,
            time=time
            )
       
        return redirect('pin')

    context = {'transaction': transaction}
    return render (request, "broker/bitcoin.html", context)

@login_required (login_url = "login")
def usdt(request):
    user = request.user

    transaction = user.transaction_set.all()

    if request.method == 'POST':
        data = request.POST
        name = request.POST.get('name')
        bank = request.POST.get('bank')
        accountnumber = request.POST.get('accountnumber')
        swift = request.POST.get('swift')
        btc_address = request.POST.get('btc_address')
        usdt_address = request.POST.get('usdt_address')
        amount = request.POST.get('amount')
        charge = request.POST.get('charge')
        status = request.POST.get('status')
        time = request.POST.get('time')


        transaction, created = Transaction.objects.get_or_create(
            user=user,
            name=name,
            bank=bank,
            accountnumber=accountnumber,
            swift=swift,
            amount=amount,
            charge=charge,
            status=status,
            time=time
            )
       
        return redirect('pin')

    context = {'transaction': transaction}
    return render (request, "broker/usdt.html", context)

@login_required (login_url = "login")
def bank(request):
    user = request.user

    transaction = user.transaction_set.all()

    if request.method == 'POST':
        data = request.POST
        name = request.POST.get('name')
        bank = request.POST.get('bank')
        accountnumber = request.POST.get('accountnumber')
        swift = request.POST.get('swift')
        btc_address = request.POST.get('btc_address')
        usdt_address = request.POST.get('usdt_address')
        amount = request.POST.get('amount')
        charge = request.POST.get('charge')
        status = request.POST.get('status')
        time = request.POST.get('time')


        transaction, created = Transaction.objects.get_or_create(
            user=user,
            name=name,
            bank=bank,
            accountnumber=accountnumber,
            swift=swift,
            amount=amount,
            charge=charge,
            status=status,
            time=time
            )
       
        return redirect('pin')

    context = {'transaction': transaction}
    return render (request, "broker/bank.html", context)

def terms(request):
    context = {}
    return render (request, "broker/terms.html", context)


