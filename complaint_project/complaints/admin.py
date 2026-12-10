from django.contrib import admin

from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'email',
        'subject',
        'category',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'category',
    )

    search_fields = (
        'name',
        'email',
        'subject',
    )