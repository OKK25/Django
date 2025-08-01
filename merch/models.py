from django.db import models
from django.utils import timezone

class MerchOrder(models.Model):
    buyer_name = models.CharField(max_length=255)
    buyer_npm = models.CharField(max_length=20)
    faculty = models.CharField(max_length=100)
    merch_name = models.CharField(max_length=255)
    price = models.IntegerField()
    quantity = models.IntegerField()
    total_price = models.IntegerField()
    order_date = models.DateTimeField(default=timezone.now)
    
    class Meta:
        db_table = 'merch_orders'
        verbose_name = 'Merch Order'
        verbose_name_plural = 'Merch Orders'
    
    def save(self, *args, **kwargs):
        self.total_price = self.price * self.quantity
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.buyer_name} - {self.merch_name}"