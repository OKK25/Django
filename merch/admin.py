from django.contrib import admin
from .models import MerchOrder

@admin.register(MerchOrder)
class MerchOrderAdmin(admin.ModelAdmin):
    list_display = ('buyer_name', 'buyer_npm', 'merch_name', 'quantity', 'total_price', 'order_date')
    list_filter = ('faculty', 'merch_name', 'order_date')
    search_fields = ('buyer_name', 'buyer_npm', 'merch_name')
    readonly_fields = ('total_price', 'order_date')
    ordering = ('-order_date',)