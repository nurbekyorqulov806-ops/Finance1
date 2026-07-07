from decimal import Decimal, InvalidOperation

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .models import MonthData, Income, Expense, MONTHS, MONTH_ORDER, CURRENCY_CHOICES


def _get_current_month_data(request):
    """Sessiyadagi joriy oy nomiga mos MonthData obyektini qaytaradi."""
    month = request.session.get('current_month')
    if not month:
        return None
    md, _ = MonthData.objects.get_or_create(user=request.user, month=month)
    return md


def login_view(request):
    if request.user.is_authenticated and request.session.get('current_month'):
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        month = request.POST.get('month', '')

        if not username or not password or not month:
            messages.error(request, "Iltimos, ism, parol va oyni to'liq kiriting.")
            return render(request, 'tracker/login.html', {'months': MONTHS})

        if month not in MONTH_ORDER:
            messages.error(request, "Noto'g'ri oy tanlandi.")
            return render(request, 'tracker/login.html', {'months': MONTHS})

        user = authenticate(request, username=username, password=password)

        if user is None:
            if User.objects.filter(username=username).exists():
                messages.error(request, "Parol noto'g'ri. Qaytadan urinib ko'ring.")
                return render(request, 'tracker/login.html', {'months': MONTHS})
            # Foydalanuvchi mavjud emas - avtomatik ro'yxatdan o'tkazamiz
            user = User.objects.create_user(username=username, password=password)

        login(request, user)
        request.session['current_month'] = month
        return redirect('home')

    return render(request, 'tracker/login.html', {'months': MONTHS})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def home(request):
    md = _get_current_month_data(request)
    if md is None:
        return redirect('login')

    has_data = md.has_data()
    totals = md.totals_by_currency() if has_data else {}

    return render(request, 'tracker/home.html', {
        'month': md.month,
        'has_data': has_data,
        'totals': totals,
    })


@login_required
def income_list(request):
    md = _get_current_month_data(request)
    if md is None:
        return redirect('login')
    incomes = md.incomes.all()
    return render(request, 'tracker/income_list.html', {
        'month': md.month,
        'incomes': incomes,
    })


@login_required
def income_add(request):
    md = _get_current_month_data(request)
    if md is None:
        return redirect('login')

    if request.method == 'POST':
        if 'bekor' in request.POST:
            return redirect('income_list')

        source = request.POST.get('source', '').strip()
        amount_raw = request.POST.get('amount', '').strip()
        currency = request.POST.get('currency', 'SUM')
        plan = request.POST.get('plan', '').strip()

        errors = []
        if not source:
            errors.append("Daromad qanday kelganini yozing.")
        if not plan:
            errors.append("Rejangizni batafsil yozing.")
        try:
            amount = Decimal(amount_raw.replace(',', '.'))
            if amount <= 0:
                errors.append("Summani to'g'ri kiriting.")
        except (InvalidOperation, ValueError):
            amount = None
            errors.append("Summani raqamda kiriting.")

        if errors:
            for e in errors:
                messages.error(request, e)
            return render(request, 'tracker/income_add.html', {
                'month': md.month,
                'currencies': CURRENCY_CHOICES,
                'form_data': request.POST,
            })

        Income.objects.create(month_data=md, source=source, amount=amount,
                               currency=currency, plan=plan)
        messages.success(request, 'Saqlandi')
        return redirect('income_list')

    return render(request, 'tracker/income_add.html', {
        'month': md.month,
        'currencies': CURRENCY_CHOICES,
    })


@login_required
def expense_list(request):
    md = _get_current_month_data(request)
    if md is None:
        return redirect('login')
    expenses = md.expenses.all()
    return render(request, 'tracker/expense_list.html', {
        'month': md.month,
        'expenses': expenses,
    })


@login_required
def expense_add(request):
    md = _get_current_month_data(request)
    if md is None:
        return redirect('login')

    if request.method == 'POST':
        if 'bekor' in request.POST:
            return redirect('expense_list')

        reason = request.POST.get('reason', '').strip()
        amount_raw = request.POST.get('amount', '').strip()
        currency = request.POST.get('currency', 'SUM')

        errors = []
        if not reason:
            errors.append("Xarajat nimaga ketganini yozing.")
        try:
            amount = Decimal(amount_raw.replace(',', '.'))
            if amount <= 0:
                errors.append("Summani to'g'ri kiriting.")
        except (InvalidOperation, ValueError):
            amount = None
            errors.append("Summani raqamda kiriting.")

        if errors:
            for e in errors:
                messages.error(request, e)
            return render(request, 'tracker/expense_add.html', {
                'month': md.month,
                'currencies': CURRENCY_CHOICES,
                'form_data': request.POST,
            })

        Expense.objects.create(month_data=md, reason=reason, amount=amount, currency=currency)
        messages.success(request, 'Saqlandi')
        return redirect('expense_list')

    return render(request, 'tracker/expense_add.html', {
        'month': md.month,
        'currencies': CURRENCY_CHOICES,
    })


@login_required
def balance_view(request):
    md = _get_current_month_data(request)
    if md is None:
        return redirect('login')
    totals = md.totals_by_currency()
    return render(request, 'tracker/balance.html', {
        'month': md.month,
        'totals': totals,
    })


@login_required
def switch_month(request):
    if request.method == 'POST':
        month = request.POST.get('month')
        if month in MONTH_ORDER:
            request.session['current_month'] = month
        return redirect('home')

    months_with_data = set(
        MonthData.objects.filter(user=request.user)
        .filter(Q(incomes__isnull=False) | Q(expenses__isnull=False))
        .values_list('month', flat=True)
    )
    current_month = request.session.get('current_month')
    return render(request, 'tracker/switch_month.html', {
        'months': MONTHS,
        'months_with_data': months_with_data,
        'current_month': current_month,
    })
