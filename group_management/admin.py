
from django.contrib import admin
from django.contrib.auth.models import Group
from django.contrib.auth.admin import GroupAdmin

# Custom Group admin
class CustomGroupAdmin(GroupAdmin):
    list_display = ('id','name',)  # কলাম
    search_fields = ('name',)  # সার্চ
    ordering = ('name',)  # অর্ডার

# পুরানো Group admin আনরেজিস্টার করে নতুনটা রেজিস্টার করা
admin.site.unregister(Group)
admin.site.register(Group, CustomGroupAdmin)
