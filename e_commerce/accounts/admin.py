from django.contrib import admin
from .models import CustomUser

@admin.register(CustomUser)
class CustomeUserAdmin(admin.ModelAdmin):
    list_display = ['id','username']