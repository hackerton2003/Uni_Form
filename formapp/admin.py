from django.contrib import admin
from .models import user

@admin.register(user)
class UserAdmin(admin.ModelAdmin):
    list_display = ('full_name','email','phone','course','submitted_at')
    list_filter = ('course','division','gender')
    search_fields = ('full_name','email','index_number')
