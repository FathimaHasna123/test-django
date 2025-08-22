from django.db import models

# Create your models here.



class Supplier(models.Model):
    name = models.CharField(max_length=255,null=True,blank=True)
    contact_email = models.EmailField()

    def __str__(self):
        return self.name



class Product(models.Model):
    name = models.CharField(max_length=255,null=True,blank=True)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2,null=True,blank=True)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name="products",null=True,blank=True)

    def __str__(self):
        return self.name



class Stock(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE, related_name="stock",null=True,blank=True)
    quantity = models.PositiveIntegerField(default=0,null=True,blank=True)

    def __str__(self):
        return self.product


class Order(models.Model):
    customer_name = models.CharField(max_length=255,null=True,blank=True)
    order_date = models.DateTimeField(auto_now_add=True,null=True,blank=True)

    def __str__(self):
        return self.customer_name



class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items",null=True,blank=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE,null=True,blank=True)
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return self.order
