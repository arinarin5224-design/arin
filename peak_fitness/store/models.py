from django.db import models
class UserAdmin(models.Model):
    username=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    ph=models.IntegerField()
    password=models.CharField(max_length=100)
class Login(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)

class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    brand = models.CharField(max_length=50)
    quantity = models.IntegerField()
    price = models.IntegerField()
    action=models.CharField(max_length=50)
    image=models.FileField()

class ManageProduct(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    brand = models.CharField(max_length=50)
    quantity = models.IntegerField()
    price = models.IntegerField()
    action=models.CharField(max_length=50)
    image=models.FileField()

class Cart(models.Model):

    session_id = models.CharField(max_length=100)
    product_id = models.IntegerField()

    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    quantity= models.CharField(max_length=50)

    price = models.IntegerField()
    image = models.FileField()

class Contact(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    subject = models.CharField(max_length=200)
    email = models.EmailField()
    message = models.TextField()
class Wishlist(models.Model):
    user = models.ForeignKey(UserAdmin, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.user} - {self.product}"

class PasswordReset(models.Model):
    user=models.ForeignKey(UserAdmin,on_delete=models.CASCADE)
    token=models.CharField(max_length=4)

class Order(models.Model):
    user = models.ForeignKey(UserAdmin, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    amount = models.IntegerField()
    product_status = models.CharField(max_length=30, default='Order Placed')
    order_date = models.DateTimeField(auto_now_add=True)

class DeliveryBoy(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    ph = models.CharField(max_length=15)
    license_no = models.CharField(max_length=50)

    username = models.CharField(max_length=100)
    password = models.CharField(max_length=200)

    status = models.CharField(max_length=20, default='Pending')

class Review(models.Model):
    user = models.ForeignKey(UserAdmin, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    review = models.TextField()
    rating = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

# Create your models here.
