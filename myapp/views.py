from django.shortcuts import render
from rest_framework import status
# Create your views here.
from .serializers import RegisterSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['POST'])
def registerView(request):
    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({"message": "creation successfull"}, status=status.HTTP_201_CREATED)
    
    print(serializer.errors)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

