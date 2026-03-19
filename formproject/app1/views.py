from pyexpat.errors import messages
from urllib import request

from django import forms
import django 
from django.shortcuts import render, redirect
from app1.forms import Employeeform,Employee
from django.core.mail import send_mail
from django.conf import settings
from .models import Product
from django.conf import settings
import os
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib import auth
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate




# Create your views here.
def employee_form(request):
    form = Employeeform()
    if request.method == 'POST':
        # Process the form data here
        form = Employeeform(request.POST)
        if form.is_valid():
            form.save()
            subject = 'Welcome to Our Company'
            message = 'Dear,thank you for joining our company! We are excited'
            recepient = form.cleaned_data['email']
            send_mail(subject, message, settings.EMAIL_HOST_USER, [recepient], fail_silently=False)  
            return redirect('/employee_list')  # Redirect to the same page after saving

    return render(request, 'employee_form.html', {'form': form})
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employee_list.html', {'employees': employees})
def employee_update(request, id):
    employee = Employee.objects.get(id=id)
    form = Employeeform(instance=employee)
    if request.method == 'POST':
        form = Employeeform(request.POST, instance=employee)
        if form.is_valid():
            form.save()
        return redirect('/employee_list')  # Redirect to the same page after saving
    return render(request, 'employee_edit.html', {'form': form})
def employee_delete(request, id):
    employee = Employee.objects.get(id=id)
    employee.delete()
    return redirect('/employee_list')  # Redirect to the same page after saving
def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        subject = 'Login Credentials'
        message = 'Hello {username}, your login credentials are:\nUsername: {username}\nPassword: {password}'.format(username=username, password=password)
        recepient = email
        send_mail(subject, message, settings.EMAIL_HOST_USER, [recepient], fail_silently=False)  
    return render(request, 'login.html')
def product(request):
    return render(request, 'product.html')
def add_product(request):   
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        quantity = request.POST.get('quantity')
        image = request.FILES.get('image')
        product = Product(name=name, price=price, quantity=quantity, image=image)
        product.save()
        return redirect('/show')  # Redirect to the same page after saving
    return render(request, 'product.html')
def show(request):
    products = Product.objects.all()
    return render(request, 'productlist.html', {'products': products})
def edit_product(request, id):
    product = Product.objects.get(id=id)
    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.price = request.POST.get('price')
        product.quantity = request.POST.get('quantity')
        if len(request.FILES):
            os.remove(product.image.path)
            product.image = request.FILES['image']
        product.save()
        return redirect('/show')  # Redirect to the same page after saving
    return render(request, 'edit_product.html', {'product': product})
def delete_product(request, id):
    product = Product.objects.get(id=id)
    if product.image and os.path.isfile(product.image.path):
        os.remove(product.image.path)
    product.delete()
    return redirect('/show')  # Redirect to the same page after saving
def register(request):
   if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        cpassword = request.POST.get('confirm_password')
        if password != cpassword:
            messages.info(request, 'Passwords do not match')
            return redirect('/register')
        if User.objects.filter(username=username).exists():
            messages.info(request, 'Username already exists')
            return redirect('/register')
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )
        user.save()
        messages.info(request, 'User created successfully')
        return redirect('/signin')
   return render(request, 'register.html')
def signin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = auth.authenticate(username=username, password=password)
        if user is not None:
            if user.is_staff:  # Check if the user is an admin
                auth.login(request, user)
                return redirect('/adminhome')  # Redirect to the admin home page
            else:
                 auth.login(request, user)
                 messages.info(request, 'Login successful')
                 return redirect('/about')  # Redirect to the employee list page after successful login
            # request.session['uid'] = user.id  # Store the user ID in the session
            # auth.login(request, user)
            # return redirect('/about')  # Redirect to the employee list page after successful login
        else:
            messages.info(request, 'Invalid username or password')
            return redirect('/signin')
    return render(request, 'signin.html')
def logout(request):
    # request.session["uid"] = ""  # Clear the session data
    # request.is_authenticated = False
    auth.logout(request)
    return redirect('/signin')  # Redirect to the login page after logout
@login_required(login_url='/signin/')
def about(request):
    return render(request, 'about.html')
    #  if request.user.is_authenticated:
    #      return render(request, 'about.html')
    #  else:           
    #         return render(request, 'signin.html')
    # if 'uid'  in request.session:
    #      return render(request, 'about.html')
    # else:           
    #     return render(request, 'signin.html')
     
def home(request):
    return render(request, 'home.html')
def adminhome(request):
    return render(request, 'adminhome.html')