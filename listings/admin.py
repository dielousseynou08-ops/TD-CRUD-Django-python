from django.contrib import admin
from .models import Band, Listing

class BandAdmin(admin.ModelAdmin):
    list_display = ["name", "year_formed","genre"]


class ListingAdmin(admin.ModelAdmin):
    list_display = ['type', 'year', 'sold']

admin.site.register(Band, BandAdmin)
admin.site.register(Listing, ListingAdmin)