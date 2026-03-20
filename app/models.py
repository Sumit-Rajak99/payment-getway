from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('men', 'Men'),
        ('women', 'Women'),
        ('kids', 'Kids'),
        
        
    ]

    name = models.CharField(max_length=100)
    description = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    quantity = models.IntegerField()
    price = models.IntegerField()
    image = models.ImageField(upload_to='products/')
    
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    
class Oreder_History(models.Model):
    order_id = models.CharField(max_length=50)
    amount= models.IntegerField()
    razorpay_transaction_id = models.CharField(max_length=100,blank=True)
    payment_status = models.BooleanField(default=False) 
