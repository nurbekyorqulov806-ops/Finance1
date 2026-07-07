from django.urls import path
from . import views

urlpatterns = [
    path('kirish/', views.login_view, name='login'),
    path('chiqish/', views.logout_view, name='logout'),
    path('', views.home, name='home'),
    path('daromadlar/', views.income_list, name='income_list'),
    path('daromadlar/qoshish/', views.income_add, name='income_add'),
    path('xarajatlar/', views.expense_list, name='expense_list'),
    path('xarajatlar/qoshish/', views.expense_add, name='expense_add'),
    path('qoldiq/', views.balance_view, name='balance'),
    path('oy-tanlash/', views.switch_month, name='switch_month'),
]
