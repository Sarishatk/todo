from django.shortcuts import render
from api_test.serializer import UserSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.shortcuts import get_list_or_404

# Create your views here.



class CreateUserAPI(APIView):

    def get(self, request):

        users = User.objects.all()

        serializer = UserSerializer(users, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):

        serializer = UserSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()  

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class ReteievUpadateDeleteViwe(APIView):

    def get(self, request, **kwargs):

        id = kwargs.get('pk')

        user =  get_list_or_404(User, id = id)

        serializer = UserSerializer(user)

        return Response(serializer.data)
    
