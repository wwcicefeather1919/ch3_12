from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
import random
# Create your views here.

def ch3_12(request,username):

    return render(request,"show.html",locals())


