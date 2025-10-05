from django.contrib.auth.admin import UserAdmin
from django.contrib import admin
from .models import *


# Register your models here.
@admin.register(User)
class UserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (('additional information', {'fields': ('phone', 'bio', 'birth_date', 'profile_picture')}), )
