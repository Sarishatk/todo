from django.shortcuts import render,redirect,get_object_or_404
from django.views.generic import View
from todo_list.forms import todoform
from todo_list.models import Task
# Create your views here.

class Todolistview(View):

    def get(self,request):

        form = todoform()

        return render(request,"todo_list.html",{'form':form})
    
    def post(self, request):

        form=todoform(request.POST)

        if form.is_valid():

            print(form.cleaned_data)

            todolist=form.save(commit= False)

            todolist.user = request.user

            todolist.save()

            return redirect('home')


class TodoUpdateView(View):

    def get(self, request, pk):

        task = get_object_or_404(Task, id=pk, user=request.user)

        form = todoform(instance=task)

        return render(request, "todo_edit.html", {"form": form})

    def post(self, request, pk):

        task = get_object_or_404(Task, id=pk, user=request.user)

        form = todoform(request.POST, instance=task)

        if form.is_valid():

            form.save()

            return redirect("home")  
        
        return render(request, "todo_edit.html", {"form": form})

class TodoDeleteView(View):

    def get(self, request, pk):
        task = get_object_or_404(Task, id=pk, user=request.user)

        return render(request, "todo_delete.html", {"task": task})
    

    def post(self, request, pk):

        task = get_object_or_404(Task, id=pk, user=request.user)

        task.delete()

        return redirect("home")
    
    

class CompleteView(View):

    def get(self, request, **kwargs):

        task_id = kwargs.get("pk")

        task = Task.objects.get(id=task_id, user=request.user)

        task.is_completed = True
        
        task.save()

        return redirect("home")