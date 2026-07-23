from django.contrib import admin
from wedding.models import Personnel

@admin.register(Personnel)
class GuestAdmin(admin.ModelAdmin):
    pass