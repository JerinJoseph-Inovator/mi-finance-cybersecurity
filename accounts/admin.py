from django.contrib import admin
from .models import User, SecurityEvent

admin.site.register(User)


@admin.register(SecurityEvent)
class SecurityEventAdmin(admin.ModelAdmin):
    list_display = ('username', 'event_type', 'ip_address', 'timestamp')
    list_filter = ('event_type', 'timestamp')
    search_fields = ('username', 'ip_address')
    ordering = ('-timestamp',)