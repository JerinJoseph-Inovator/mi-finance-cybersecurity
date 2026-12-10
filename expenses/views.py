from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import ExpenseForm
from .models import Expense
from django.http import Http404
from django.db import connection


@login_required
def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)

        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('add_expense')
    else:
        form = ExpenseForm()

    return render(request, 'expenses/add_expense.html', {'form': form})



@login_required
def expense_list(request):

    search = request.GET.get('search', '')
    # Flaw 3 — A03: Injection (SQL Injection)
    # VULNERABLE IMPLEMENTATION
    # SQL Injection: user input is directly inserted into SQL.
    query = (
        "SELECT * FROM expenses_expense "
        "WHERE user_id = %s "
        "AND description LIKE '%%" + search + "%%' "
        "ORDER BY date DESC"
    )

    expenses = Expense.objects.raw(query, [request.user.id])

    # A03 - THE FIX
    # Use parameterized ORM queries.
    # expenses = Expense.objects.filter(
    #     user=request.user,
    #     description__icontains=search
    # ).order_by('-date')

    total = sum(expense.amount for expense in expenses)

    return render(request, 'expenses/expense_list.html', {
        'expenses': expenses,
        'total': total,
        'search': search
    })

@login_required
def edit_expense(request, expense_id):

    # Flaw 1 — A01: Broken Access Control (IDOR).
    # VULNERABLE: Does not check whether the expense belongs to the logged-in user.
    expense = get_object_or_404(Expense, id=expense_id)

    # THE FIX:
    # try:
    #     expense = get_object_or_404(
    #         Expense,
    #         id=expense_id,
    #         user=request.user
    #     )
    # except Http404:
    #     return render(
    #         request,
    #         'expenses/expense_not_found.html',
    #         status=404
    #     )

    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)

        if form.is_valid():
            form.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm(instance=expense)

    return render(request, 'expenses/edit_expense.html', {
        'form': form,
        'expense': expense
    })



@login_required
def delete_expense(request, expense_id):
    expense = get_object_or_404(
        Expense,
        id=expense_id,
        user=request.user
    )

    if request.method == 'POST':
        expense.delete()
        return redirect('expense_list')

    return render(request, 'expenses/delete_expense.html', {
        'expense': expense
    })