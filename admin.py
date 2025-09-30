from django.contrib import admin
from myapp.models import Contact, Category, Team, Dish, Profile, Order, Payment, Booking, Menu

admin.site.site_header = "FoodZone | Admin"

class ContactAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'subject', 'added_on', 'is_approved']

class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'added_on', 'updated_on']

class TeamAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'added_on', 'updated_on']

class DishAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'added_on', 'updated_on']

class PaymentAdmin(admin.ModelAdmin):
    list_display = ['id', 'order', 'amount', 'payment_method', 'payment_date']

class BookingAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'date', 'time', 'number_of_guests', 'created_at']

class MenuAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'is_available', 'added_on']

admin.site.register(Contact, ContactAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Team, TeamAdmin)
admin.site.register(Dish, DishAdmin)
admin.site.register(Profile)
admin.site.register(Order)
admin.site.register(Payment, PaymentAdmin)
admin.site.register(Booking, BookingAdmin)
admin.site.register(Menu, MenuAdmin)