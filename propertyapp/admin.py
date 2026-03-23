from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import (
    User, Customer, Reviewer, Product, Images,
    Purchase, Cart, Review, Reviewmedia,
    Productfeedback, Qna
)

# Register your custom User model using built-in UserAdmin
admin.site.register(User, UserAdmin)

# Register the rest normally
admin.site.register(Customer)
admin.site.register(Reviewer)
admin.site.register(Product)
admin.site.register(Images)
admin.site.register(Purchase)
admin.site.register(Cart)
admin.site.register(Review)
admin.site.register(Reviewmedia)
admin.site.register(Productfeedback)
admin.site.register(Qna)

# Register your models here.
