from django.shortcuts import render,redirect
from django.views.generic import View
from user_app.forms import userRegistration # Create your views here.
from user_app.models import User
from django.contrib.auth import authenticate,login,logout
from todo_list.models import Task

class userRegistrationview(View):

    def get(self, request):

        form = userRegistration()

        return render(request,'signup.html',{'form':form})
    
    def post(self, request):

        print(request.POST)

        username = request.POST.get('username')

        first_name = request.POST.get('first_name')

        last_name = request.POST.get('last_name')

        email = request.POST.get('email')

        password= request.POST.get('password')

        User.objects.create_user(username=username,first_name = first_name,last_name =last_name,email=email,password=password)

        form = userRegistration()

        return render(request,'signup.html',{'form':form})


class LoginView(View):

    def get(self, request):

        return render(request,"login.html")
    
    def post(self, request):

        username = request.POST.get('username')

        password = request.POST.get('password')

        user = authenticate(request,username = username, password  = password)

        if user:

            login(request,user)

            return redirect('signup')
        
        return redirect('login')

        
    
class logOut(View):

    def get(self,request):

        logout(request)

        return redirect("login")


class BaseView(View):

    def get(self, request):

        query = request.GET.get("q")  
        
        tasks = Task.objects.filter(user=request.user) 

        if query:
            tasks = tasks.filter(task__icontains=query)  

        return render(request, "home.html", {"task": tasks})
