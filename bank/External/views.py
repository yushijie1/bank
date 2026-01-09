from django.shortcuts import render
from .models import AccountInfo
from django.http import HttpResponse


from decimal import Decimal
# Create your views here.
def login_view(request):
    if request.method == 'POST':
        account_name = request.POST.get('account_name')
        account_password = request.POST.get('account_password')
        
        queryset = AccountInfo.objects.filter(account_name=account_name, account_password=account_password)
        if queryset.exists():
            request.session['account_name'] = account_name
            return render(request, 'ATM.html')
        
    return render(request, 'login.html')


def Create_account(request):
    if request.method == "POST":
        account_name = request.POST.get("account_name")
        account_password=request.POST.get("account_password")
        account_balance=float(0)
        account_status=1
        account=AccountInfo.objects.create(
            account_name=account_name,
            account_password=account_password,
            account_balance=account_balance,
            account_status=account_status

        )
        return render(request, 'ATM.html')
    return render(request, "Create_account.html")

def Save_Money(request):
    if request.method == "POST":
        account_balance=request.POST.get("balance")
        account_name=request.session['account_name']
        query = AccountInfo.objects.get(account_name=account_name)
        query.account_balance += Decimal(account_balance)
        query.save()
        return render(request, 'ATM.html')
    return render(request, "Save_Money.html")
    

def Withdraw_money(request):
    account_name=request.session['account_name']
    query = AccountInfo.objects.get(account_name=account_name)
    if request.method == "POST":
        account_balance=request.POST.get("balance")
        if query.account_status=="1":
            if query.account_balance>=Decimal(account_balance):
                query.account_balance -= Decimal(account_balance)
                query.save()
                return render(request, 'ATM.html')
            else :
                return render(request,'Withdraw_money.html',{"context":"当前余额不足"})
        else :
            return render(request,'Withdraw_money.html',{"当前账户已被冻结"})
    return render(request,'Withdraw_money.html',{"context":query.account_balance})

def ATM(request):
    return render(request, 'ATM.html')

def Query_money(request):
    account_name=request.session['account_name']
    query = AccountInfo.objects.get(account_name=account_name)
    print(query)
    context={"username":query.account_name,"balance":query.account_balance,"status":query.account_status}
    print(context)
    return render(request, 'info.html',context)


def transfer(request):
    account_name=request.session['account_name']
    query = AccountInfo.objects.get(account_name=account_name)
    if request.method == "POST":
        transfer_account_name = request.POST.get("account_name")
        transfer_balance=request.POST.get("transfer")
        query = AccountInfo.objects.get(account_name=account_name)
        if query.account_status=="1":
            if query.account_balance>=Decimal(transfer_balance):
                query.account_balance -= Decimal(transfer_balance)
                query.save()
                query = AccountInfo.objects.get(account_name=transfer_account_name)
                query.account_balance += Decimal(transfer_balance)
                query.save()
                return render(request,"ATM.html")
            else :
                return render(request,"transfer.html",{"context":"当前账户余额不足，请充值"})
        else :
            return render(request,"transfer.html",{"context":"当前账户已被冻结"})
    query = AccountInfo.objects.get(account_name=account_name)     
    return render(request,"transfer.html",{"context":query.account_balance})


def Change_password(request):
    account_name=request.session['account_name']
    if request.method == "POST":
        old_account_password=request.POST.get("old_account_password")
        new_account_password=request.POST.get("new_account_password")
        query = AccountInfo.objects.filter(account_name=account_name, account_password=old_account_password)
        if old_account_password==new_account_password:
            return render(request,"Change_password.html",{"context":"新旧密码相同，请重新输入"})
        else :
            if query.exists() :
                query1=AccountInfo.objects.get(account_name=account_name)
                query1.account_password=new_account_password
                query1.save()
                if 'account_name' in request.session: 
                    del request.session['account_name']
                return render(request,"login.html")
            else :
                return render(request,"Change_password.html",{"context":"旧密码不正确"})
    return render(request,"Change_password.html",{"context":"请输入新密码"})
            


def Account_frozen(request):
    account_name=request.session['account_name']
    status=request.GET.get("status")
    print(111,status)
    query=AccountInfo.objects.get(account_name=account_name)
    query.account_status=status
    query.save()
    return render(request,"ATM.html")



        





        


