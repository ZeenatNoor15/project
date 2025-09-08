from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User

class SignUp(APIView):
    def post(self, request):
        username=request.data.get('username')
        email=request.data.get('email')
        password=request.data.get('password')
        
        if not username or not password:    
            return Response({"ERROR:" "You have not added any username and password"}, status=400)
        
        if User.objects.filter(username=username).exists():
           return Response({"ERROR": "Username already exists"}, status=400)
       
        if User.objects.filter(email=email).exists(): 
            return Response({"ERROR":"Email already exists"}, status=400)
        
        user=User.objects.create_user(username=username, password=password, email=email)
        return Response({"MESSAGE": "sUCCESSFULLY USER CREATED"}, status=201)
            
           
