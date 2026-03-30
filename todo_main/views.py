from  django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login as auth_login,logout as auth_logout
#Absolute Import
from todo_main import models
from todo_main.models import Todo
#Relative Import 
# from .models import Todo

#import user model(table)
from django.contrib.auth.models import User

def signup(request):
    if request.method == 'POST':
       username  = request.POST.get('fnm')
       email  = request.POST.get('email')
       password = request.POST.get('pwd')

       my_user = User.objects.create_user(username,email,password)
       return redirect('login')
       

    return render(request,'signup.html')


def login(request):
    if request.method == 'POST':
      username  = request.POST.get('fnm')
      password = request.POST.get('pwd')
      user = authenticate(username=username,password=password)

      if user:
         auth_login(request,user)
         # print(request.user)
         return redirect('todo')
      else:
         return redirect('login')


    return render(request,'login.html')


def todo(request):
   if request.method == 'POST':
      title = request.POST.get('title')
      obj = Todo.objects.create(title=title,user=request.user)

      res = Todo.objects.filter(user=request.user).order_by('date') #returns a uerySet
      return render(request,'home.html',{'res':res})
   
   res = models.Todo.objects.filter(user=request.user).order_by('date')
   return render(request,'home.html',{'res':res})


def edit_todo(request, srno):
   if request.method == 'POST':
      title = request.POST.get('title')
      todo = Todo.objects.get(srno=srno, user=request.user)
      todo.title = title
      todo.save()
      return redirect('todo')
   
   todo = Todo.objects.get(srno=srno, user=request.user)
   return render(request, 'edit.html', {'todo': todo})


def delete_todo(request, srno):
   todo = Todo.objects.get(srno=srno, user=request.user)
   todo.delete()
   return redirect('todo')


def logout(request):
   auth_logout(request)
   return redirect('login')
