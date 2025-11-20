from django.contrib.auth.models import User
from django.db import models

class KoylakModel(models.Model):
    nomi=models.CharField(max_length=100)
    haqida=models.TextField()
    image=models.ImageField(upload_to='images/')
    narxi=models.IntegerField()

    def __str__(self):
        return self.nomi

class KarzinkaModel(models.Model):
    egasi=models.ForeignKey(User,on_delete=models.CASCADE)
    mahsulot=models.ForeignKey(KoylakModel,on_delete=models.CASCADE)
    soni=models.IntegerField(default=1)
    yaratilgan_vaqt=models.DateTimeField(auto_now_add=True)

    @property
    def umumiysumma(self):
        summa=self.mahsulot.narxi * self.soni
        return summa

    def __str__(self):
        return self.mahsulot.nomi

class BuyurtmaModel(models.Model):
    karzinka=models.ForeignKey(KarzinkaModel,on_delete=models.CASCADE,blank=True,null=True)
    egasi=models.ForeignKey(User,on_delete=models.CASCADE)
    manzil=models.TextField()
    telefon=models.CharField(max_length=100)
    qabul_qiluvchi=models.CharField(max_length=100)
    yaratilgan_vaqti=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.qabul_qiluvchi

class Qidiruv(models.Model):
    nomi=models.CharField(max_length=100)
    tafsif=models.TextField()

    def __str__(self):
        return self.nomi