from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Sum
from .models import Transaction, SavingsGoal
from .forms import TransactionForm, GoalForm

# --- 1. Dashboard (ALREADY DONE) ---
@login_required
def dashboard(request):
    income_total = Transaction.objects.filter(user=request.user, type='income').aggregate(Sum('amount'))['amount__sum'] or 0
    expense_total = Transaction.objects.filter(user=request.user, type='expense').aggregate(Sum('amount'))['amount__sum'] or 0
    net_balance = income_total - expense_total
    
    goals = SavingsGoal.objects.filter(user=request.user)
    transactions = Transaction.objects.filter(user=request.user).order_by('-date')[:5] # Get last 5 transactions

    context = {
        'income_total': income_total,
        'expense_total': expense_total,
        'net_balance': net_balance,
        'goals': goals,
        'transactions': transactions
    }
    return render(request, 'core/dashboard.html', context)

# --- 2. Authentication Views ---
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'core/register.html', {'form': form})

# Note: Login/Logout are handled mainly by URLs, but we need the templates.

# --- 3. Transaction Views ---
@login_required
def add_transaction(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user # Link to current user
            transaction.save()
            return redirect('dashboard')
    else:
        form = TransactionForm()
    return render(request, 'core/transaction_form.html', {'form': form})

# --- 4. Goal Views ---
@login_required
def add_goal(request):
    if request.method == 'POST':
        form = GoalForm(request.POST)
        if form.is_valid():
            goal = form.save(commit=False)
            goal.user = request.user
            goal.save()
            return redirect('dashboard')
    else:
        form = GoalForm()
    return render(request, 'core/goal_form.html', {'form': form})