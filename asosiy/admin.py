from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import *
@admin.register(KoylakModel)
class KoylakModelAdmin(admin.ModelAdmin):
    list_display = ('nomi','haqida','narxi')

@admin.register(KarzinkaModel)
class KarzinkaAdmin(admin.ModelAdmin):
    list_display = ('egasi','mahsulot','soni','yaratilgan_vaqt')

@admin.register(BuyurtmaModel)
class BuyurtmaModelAdmin(admin.ModelAdmin):
    list_display = ('egasi','yaratilgan_vaqti','qabul_qiluvchi')
admin.site.register(Qidiruv)


class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'last_login', 'date_joined')

admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)