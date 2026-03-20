from django.contrib import admin
from .models import Room, Message, UserProfile, Call


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_private', 'created_at', 'member_count')
    list_filter = ('is_private', 'created_at')
    search_fields = ('name', 'slug')
    filter_horizontal = ('members',)
    
    def member_count(self, obj):
        return obj.members.count()
    member_count.short_description = 'Nombre de membres'


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('user', 'room', 'message_type', 'content_preview', 'timestamp')
    list_filter = ('message_type', 'timestamp', 'room')
    search_fields = ('content', 'user__username', 'room__name')
    date_hierarchy = 'timestamp'
    
    def content_preview(self, obj):
        if obj.content:
            return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
        return f'[{obj.message_type}]'
    content_preview.short_description = 'Contenu'


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'is_online', 'last_seen', 'status')
    list_filter = ('is_online', 'last_seen')
    search_fields = ('user__username', 'status')


@admin.register(Call)
class CallAdmin(admin.ModelAdmin):
    list_display = ('caller', 'receiver', 'call_type', 'status', 'duration_display', 'started_at')
    list_filter = ('call_type', 'status', 'started_at')
    search_fields = ('caller__username', 'receiver__username')
    date_hierarchy = 'started_at'
    
    def duration_display(self, obj):
        if obj.duration:
            minutes = obj.duration // 60
            seconds = obj.duration % 60
            return f'{minutes}m {seconds}s'
        return '0s'
    duration_display.short_description = 'Durée'
