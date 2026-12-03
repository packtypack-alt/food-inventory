from django.shortcuts import render
from django.http import HttpResponse

def test_views (request):
    return HttpResponse('Inventory is working')