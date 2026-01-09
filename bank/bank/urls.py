"""
URL configuration for bank project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from External import views
    

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', views.login_view, name='login'),
    path('Create_account/',views.Create_account,name='Create_account'),
    path('Save_Money/',views.Save_Money,name='Save_Money'),
    path("Withdraw_money/",views.Withdraw_money,name="Withdraw_money"),
    path("ATM/",views.ATM,name="ATM"),
    path("Query_money/",views.Query_money,name="Query_money"),
    path("transfer/",views.transfer,name="transfer"),
    path("Change_password/",views.Change_password,name="Change_password"),
    path("Account_frozen/",views.Account_frozen,name="Account_frozen")
]
