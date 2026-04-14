from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(UserAdmin)
admin.site.register(Login)
admin.site.register(Product)
admin.site.register(ManageProduct)
admin.site.register(Cart)
admin.site.register(Contact)
admin.site.register(Wishlist)
admin.site.register(PasswordReset)
admin.site.register(Order)