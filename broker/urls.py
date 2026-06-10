from django.urls import path
from django.contrib.auth import views as auth_views
from . import views


urlpatterns = [
    path ('', views.index, name = "index"),
    path('2/', views.two, name='two'),
    path('3/', views.three, name='three'),
    path('4/', views.four, name='four'),
    path('9/', views.nine, name='nine'),
    path('13/', views.onethree, name='onethree'),
    path('14/', views.onefour, name='onefour'),
    path('15/', views.onefive, name='onefive'),
    path('218/', views.twooneeight, name='twooneeight'),
    path('about/', views.about, name='about'),
    path('buy/', views.buy, name='buy'),
    path('cars/', views.cars, name='cars'),
    path('contact/', views.contact, name='contact'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('deposit/', views.deposit, name='deposit'),
    path('forgot_password/', views.forgot_password, name='forgot_password'),
    path('help_center/', views.help_center, name='help_center'),
    path('history/', views.history, name='history'),
    path('investment/', views.investment, name='investment'),
    path('investments/', views.investments, name='investments'),
    path('kyc/', views.kyc, name='kyc'),
    path ('login/', views.custom_login, name = "login"),
    path ('logout/', views.custom_logout, name = "logout"),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('privacy/', views.privacy, name='privacy'),
    path('profile/', views.profile, name='profile'),
    path('register/', views.register, name='register'),
    path('support/', views.support, name='support'),
    path('wallet/', views.wallet, name='wallet'),
    path('terms/', views.terms, name='terms'),
    path('bitcoin/', views.bitcoin, name='bitcoin'),
    path('usdt/', views.usdt, name='usdt'),
    path('bank/', views.bank, name='bank'),
    path('crypto/', views.crypto, name='crypto'),
    path('pin/', views.pin, name='pin'),
    

 ]