from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['POST'])
def add(request):
    a = request.data['a']
    b = request.data['b']
    result = a + b
    return Response({"result": result})

@api_view(['POST'])
def subtract(request):
    a = request.data['a']
    b = request.data['b']
    result = a - b
    return Response({"result": result})

@api_view(['POST'])
def multiply(request):
    a = request.data['a']
    b = request.data['b']
    result = a * b
    return Response({"result": result})

@api_view(['POST'])
def divide (request):
    a = request.data['a']
    b = request.data['b']
    result = a / b
    return Response({"result": result})

