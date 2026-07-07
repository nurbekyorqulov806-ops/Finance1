from django.contrib import admin
from .models import MonthData, Income, Expense

admin.site.register(MonthData)
admin.site.register(Income)
admin.site.register(Expense)
