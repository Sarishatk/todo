"""
URL configuration for todo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from user_app.views import userRegistrationview,LoginView,logOut,BaseView
from todo_list.views import Todolistview,TodoUpdateView,TodoDeleteView,CompleteView
from api_test.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup/', userRegistrationview.as_view(),name='signup'),
    path('login/',LoginView.as_view(),name='login'),
    path('logout/',logOut.as_view(),name='task_add'),
    path("",BaseView.as_view(),name='home'),
    path('todolist/',Todolistview.as_view(),name='add_list'),
    path('update/<int:pk>/', TodoUpdateView.as_view(), name="update"),
    path('delete/<int:pk>/', TodoDeleteView.as_view(), name='delete'),
    path("complete/<int:pk>/", CompleteView.as_view(), name="complete"),
    path('create-user/', CreateUserAPI.as_view(), name='create-user'),
    path(
    'retrieve/update/delete/<int:pk>/',
    ReteievUpadateDeleteViwe.as_view(),
    name='retrieve_update_delete'
    )]
