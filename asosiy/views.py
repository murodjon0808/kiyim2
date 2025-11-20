from idlelib.query import Query

from django.contrib.auth import *
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect

from asosiy.forms import RegisterForm, LoginForm, BuyurtmaForm
from asosiy.models import KoylakModel, KarzinkaModel, BuyurtmaModel
from .models import Qidiruv

def home(request):
    maxsulotlar=KoylakModel.objects.all()

    context={
        'maxsulotlar':maxsulotlar
    }
    return render(request,'index.html',context)



def karzinkagaqoshish(request,kiyim_id):
    koylak=KoylakModel.objects.get(id=kiyim_id)
    try:
        karzinka=KarzinkaModel.objects.get(mahsulot=koylak,egasi=request.user)
        karzinka.soni+= 1
        karzinka.save()
    except :
        cart=KarzinkaModel.objects.create(
            egasi=request.user,
            mahsulot=koylak
        )
        cart.save()
    return redirect('home')



def karzinkanikorish(request):
    karzinkalar=KarzinkaModel.objects.filter(egasi=request.user)
    context={
        'karzinkalar':karzinkalar,
    }
    return render(request,'karzinka.html',context)


def registerview(request):
    form=RegisterForm()
    if request.method=='POST':
        form=RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = user.username.lower()
            user.save()
            login(request,user)
            return redirect('home')
    context={
        'form':form
    }
    return render(request,'form.html',context)


def loginview(request):
    form=LoginForm()
    if request.method=='POST':
        form=LoginForm(request.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user = authenticate(username=username, password=password)
            if user:
                login(request,user)
                return redirect('home/')
    context={
        'form':form
    }
    return render(request,'form.html',context)

def deletecartitem(request,kiyim_id):
    cart=KarzinkaModel.objects.get(id=kiyim_id)
    cart.delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

def addorder(request):
    karzinkalar=KarzinkaModel.objects.filter(egasi=request.user)
    if request.method=='POST':
        form=BuyurtmaForm(request.POST)
        if form.is_valid():
            manzil=form.cleaned_data['manzil']
            telefon=form.cleaned_data['telefon']
            qabul_qiluvchi=form.cleaned_data['qabul_qiluvchi']
            for karzinka in karzinkalar:
                BuyurtmaModel.objects.create(
                    egasi=request.user,
                    manzil=manzil,
                    telefon=telefon,
                    qabul_qiluvchi=qabul_qiluvchi,
                    karzinka=karzinka
                )
                karzinka.delete()
            return redirect('karzinkanikorish')
    else:
        form=BuyurtmaForm()
    return render(request,'form.html',{'form':form})


def home(request):
    q = request.GET.get('q', '')
    if q:
        maxsulotlar = KoylakModel.objects.filter(nomi__icontains=q)
    else:
        maxsulotlar = KoylakModel.objects.all()

    context = {
        'maxsulotlar': maxsulotlar,
        'q': q,
    }
    return render(request, 'index.html', context)


def admin_uchun(request):
    egasi=KarzinkaModel.objects.filter(egasi=request.user)
    context={
        'admin_uchun': egasi,
    }
    return render(request, 'admin.html', context)