from django.urls import path
from . import views
urlpatterns = [
    path('', views.employee_form, name='employee_form'),
    path('employee_list/', views.employee_list, name='employee_list'),
    path('employee_update/<int:id>/', views.employee_update, name='employee_update'),
    path('employee_delete/<int:id>/', views.employee_delete, name='employee_delete'),
    path('login/', views.login, name='login'),
    path('product/', views.product, name='product'),
    path('addproduct/', views.add_product, name='addproduct'),
    path('show/', views.show, name='show'),
    path('edit_product/<int:id>/', views.edit_product, name='edit_product'),
    path('delete_product/<int:id>/', views.delete_product, name='delete_product'),
    path('register/', views.register, name='register'),
    path('signin/', views.signin, name='signin'),
    path('logout/', views.logout, name='logout'),
    path('about/', views.about, name='about'),
    path('home/', views.home, name='home'),
    path('adminhome/', views.adminhome, name='adminhome'),
]