from django.contrib import admin
from .models import Customer

# Register your models here.
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['get_name', 'user', 'address', 'mobile']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'mobile']
    list_filter = ['user__date_joined']
    
    def get_name(self, obj):
        return obj.get_name
    get_name.short_description = 'Full Name'
