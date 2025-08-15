import pandas as pd ### For reading the csv file
import numpy as np ##### For joins the different array
import os
import pickle
from django.shortcuts import render,redirect
from django.shortcuts import get_object_or_404
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render
from django.http import HttpResponse
from django.forms import inlineformset_factory
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import *
from .forms import CreateUserForm
from tensorflow.keras.preprocessing.image import img_to_array
from keras.models import load_model
from keras.preprocessing import image
from geopy.geocoders import Nominatim

# Create your views here.
def registerPage(request):
    if request.user.is_authenticated:
        return redirect('home')
    else:
        form = CreateUserForm()
        if request.method == 'POST':
            form = CreateUserForm(request.POST)
            if form.is_valid():
                form.save()
                user = form.cleaned_data.get('username')
                messages.success(request, 'Account was created for ' + user)
                return redirect('login')

        context = {'form': form}
        return render(request, 'accounts/register.html', context)

def loginPage(request):
    if request.user.is_authenticated:
        return redirect('home')
    else:
        if request.method == 'POST':
            username = request.POST.get('username')
            password = request.POST.get('password')

            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                messages.info(request, 'Username OR password is incorrect')

        context = {}
        return render(request, 'accounts/login.html', context)

def logoutUser(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def home(request):
    return render(request, 'accounts/index.html')

@login_required(login_url='login')
def products(request):
	return render(request, 'accounts/products.html')

IMG_WIDTH = 224
IMG_HEIGHT = 224

@login_required(login_url='login')
def productss(request):
    city=(request.POST.dict()['val1'])
    geolocator = Nominatim(user_agent="my_user_agent")
    country = "INDIA"
    loc = geolocator.geocode(city + ',' + country)
    a = loc.latitude
    b = loc.longitude
    loaded_model = pickle.load(open('knn_model.sav', 'rb'))
    predict1 = loaded_model.predict([[a, b]])
    print(predict1)
    context = {
        "p1": predict1[0]
    }
    return render(request, "accounts/shops.html", context)

model = load_model('weights.h5')

@login_required(login_url='login')
def predict(request):
    Region_Id = int(request.POST.dict()['region'])
    fileObj = request.FILES["document"]
    fs = FileSystemStorage()
    filename = "uploaded.jpg"  # Specify the desired filename
    filePathName = fs.save(filename, fileObj)
    # filePathName = fs.save(fileObj.name, fileObj)
    filePathName = fs.url(filePathName)
    test_image = "." + filePathName



    test_image = image.load_img(test_image, target_size=(224, 224))
    test_image = image.img_to_array(test_image)
    test_image = np.expand_dims(test_image, axis=0)

    # Get the class probabilities using the model
    probabilities = model.predict(test_image)

    # Get the index of the class with the highest probability
    result = np.argmax(probabilities)

    print("Predicted Class:", result)
    aa=''
    bb=''
    if result==0:
        aa=r"media/alluvial.jpg"
        bb="Alluvial"
    elif result==1:
        aa=r"media/black.jpg"
        bb = "Black"
    elif result==2:
        aa=r"media/clay.jpg"
        bb = "Clay"
    elif result==3:
        aa=r"media/red.jpg"
        bb = "Red"
    print(bb)
    print(aa,"this is my aa")

    loaded_model = pickle.load(open('rf_model.sav', 'rb'))

    crop = loaded_model.predict([[Region_Id,result]])

    return render(request, "accounts/result.html",{"p1":crop[0],"img":aa,"soil":bb})

