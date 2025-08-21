from django.contrib import admin
from .models import Category, Policy, PolicyRecord, Question, Contact

# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['category_name', 'creation_date']
    search_fields = ['category_name']
    list_filter = ['creation_date']

@admin.register(Policy)
class PolicyAdmin(admin.ModelAdmin):
    list_display = ['policy_name', 'category', 'sum_assurance', 'premium', 'tenure', 'creation_date']
    search_fields = ['policy_name', 'category__category_name']
    list_filter = ['category', 'creation_date']

@admin.register(PolicyRecord)
class PolicyRecordAdmin(admin.ModelAdmin):
    list_display = ['customer', 'Policy', 'status', 'creation_date']
    search_fields = ['customer__user__username', 'Policy__policy_name']
    list_filter = ['status', 'creation_date']

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['customer', 'description', 'admin_comment', 'asked_date']
    search_fields = ['customer__user__username', 'description']
    list_filter = ['asked_date']

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'created_date', 'is_read']
    search_fields = ['name', 'email', 'message']
    list_filter = ['is_read', 'created_date']
    readonly_fields = ['created_date']
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.order_by('-created_date')
