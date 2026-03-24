from django.shortcuts import render,redirect,get_object_or_404
from .models import Expense
from .forms import ExpenseForm
from django.db.models import Sum
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
 

# Create your views here.
    

@login_required
def dashboard(request):
    expenses = Expense.objects.filter(user=request.user)

    total = expenses.aggregate(Sum("amount"))["amount__sum"] or 0
    # Category-wise data
    category_data = (
        expenses.values('category')
        .annotate(total=Sum('amount'))
    )

    labels = [item['category'] for item in category_data]
    data = [item['total'] for item in category_data]

    return render(request, 'dashboard.html', {
        'expenses': expenses,
        'total': total,
        'labels': labels,
        'data': data
    })



def add_expense(request):
    form = ExpenseForm(request.POST or None)
    
    
    if form.is_valid():
        expense = form.save(commit=False)
        expense.user=request.user
        expense.save()
        return redirect("dashboard")
    return render(request, 'add_expense.html', {'form': form})


def signup(request):
    form = UserCreationForm(request.POST or None)

    # Add Bootstrap classes
    for field in form.fields.values():
        field.widget.attrs['class'] = 'form-control'

    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('dashboard')

    return render(request, 'signup.html', {'form': form})


def edit_expense(request,id):
    expense=get_object_or_404(Expense,id=id,user=request.user)
    form = ExpenseForm(request.POST or None,instance=expense)
    
    if form.is_valid():
        form.save()
        return redirect("dashboard")
    
    return render(request,"add_expense.html",{"form":form})


def delete_expense(request,id):
    expense=get_object_or_404(Expense,id=id,user=request.user)
    expense.delete()
    return redirect("dashboard")

