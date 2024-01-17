# -*- coding: utf-8 -*-
from django.contrib import admin
# Register your models here.
from .models import Error


@admin.register(Error)
class ErrorAdmin(admin.ModelAdmin):
    list_filter = [
        "fixed",
    ]
    list_display = [
        "name",
        "error_message",
        "occur_time"
    ]

    def has_change_permission(self, request, obj=None):
        return False

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
