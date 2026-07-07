from django.contrib.auth.models import User
from django.db import models

MONTHS = [
    ('Yanvar', 'Yanvar'),
    ('Fevral', 'Fevral'),
    ('Mart', 'Mart'),
    ('Aprel', 'Aprel'),
    ('May', 'May'),
    ('Iyun', 'Iyun'),
    ('Iyul', 'Iyul'),
    ('Avgust', 'Avgust'),
    ('Sentabr', 'Sentabr'),
    ('Oktabr', 'Oktabr'),
    ('Noyabr', 'Noyabr'),
    ('Dekabr', 'Dekabr'),
]

MONTH_ORDER = [m[0] for m in MONTHS]

CURRENCY_CHOICES = [
    ('SUM', "so'm"),
    ('USD', 'dollar'),
]


class MonthData(models.Model):
    """Foydalanuvchining bitta oy uchun kirim/chiqim maʼlumotlari."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='months')
    month = models.CharField(max_length=20, choices=MONTHS)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'month')
        ordering = ['id']

    def __str__(self):
        return f'{self.user.username} - {self.month}'

    def totals_by_currency(self):
        """Har bir valyuta uchun {currency: (daromad, xarajat, qoldiq)} lug'ati."""
        result = {}
        for code, _ in CURRENCY_CHOICES:
            income_sum = sum(i.amount for i in self.incomes.all() if i.currency == code)
            expense_sum = sum(e.amount for e in self.expenses.all() if e.currency == code)
            if income_sum or expense_sum:
                result[code] = {
                    'income': income_sum,
                    'expense': expense_sum,
                    'balance': income_sum - expense_sum,
                }
        return result

    def has_data(self):
        return self.incomes.exists() or self.expenses.exists()


class Income(models.Model):
    month_data = models.ForeignKey(MonthData, on_delete=models.CASCADE, related_name='incomes')
    source = models.CharField(max_length=255, verbose_name="Daromad qanday keldi")
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default='SUM')
    plan = models.TextField(verbose_name="Qanchasini qanday ishlatish rejalashtirilgan")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']


class Expense(models.Model):
    month_data = models.ForeignKey(MonthData, on_delete=models.CASCADE, related_name='expenses')
    reason = models.CharField(max_length=255, verbose_name="Xarajat nimaga ketdi")
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default='SUM')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
