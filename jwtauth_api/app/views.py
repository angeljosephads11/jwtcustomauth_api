from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.authentication import JWTAuthentication
from app.models import User
from app.serializers import UserSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
class Register(APIView):
    def post(self,request):
        serializer_instance=UserSerializer(data=request.data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_200_OK)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)
class UserDetails(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    def get(self,request):
        user = request.user
        serializer_instance=UserSerializer(user)
        return Response(serializer_instance.data,status=status.HTTP_200_OK)

class JWTLogout(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    def post(self,request):
        refresh_token=request.data['refresh']
        if not(refresh_token):
            return Response({'message':'refresh token is required'},status=status.HTTP_400_BAD_REQUEST)
        else:
            try:
                refresh=RefreshToken(refresh_token)
                refresh.blacklist()
                return Response({'message':'logout successfully'})
            except:
                return Response({'message':'invalid or expired refresh token'},status=status.HTTP_400_BAD_REQUEST)
