from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

from .models import PlayerProfile, GameRun, MobType


# Optional: Register a custom User admin if you want to show profiles inline
class PlayerProfileInline(admin.StackedInline):
    model = PlayerProfile
    can_delete = False
    verbose_name_plural = 'Player Profile'
    fk_name = 'user'


class CustomUserAdmin(UserAdmin):
    inlines = (PlayerProfileInline,)
    list_display = ('username', 'email', 'date_joined', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'groups')
    search_fields = ('username', 'email')
    ordering = ('username',)
    
    def get_inline_instances(self, request, obj=None):
        if not obj:
            return list()
        return super(CustomUserAdmin, self).get_inline_instances(request, obj)


# Unregister the default User admin and register our custom one
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)


@admin.register(PlayerProfile)
class PlayerProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'chosen_gender', 'total_games', 'total_kills', 'best_score', 'best_time')
    list_filter = ('chosen_gender',)
    search_fields = ('user__username',)
    readonly_fields = ('total_games', 'total_kills', 'best_score', 'best_time')
    
    fieldsets = (
        (None, {
            'fields': ('user', 'chosen_gender')
        }),
        ('Stats', {
            'fields': ('total_games', 'total_kills', 'best_time', 'best_score'),
            'classes': ('collapse',),
        }),
    )


@admin.register(GameRun)
class GameRunAdmin(admin.ModelAdmin):
    list_display = ('player', 'score', 'duration_seconds', 'kills', 'survived', 'started_at')
    list_filter = ('survived', 'started_at')
    search_fields = ('player__username',)
    date_hierarchy = 'started_at'
    readonly_fields = ('started_at',)
    
    fieldsets = (
        (None, {
            'fields': ('player', 'duration_seconds', 'kills', 'score', 'survived', 'died_to_mob_type')
        }),
        ('Timestamps', {
            'fields': ('started_at',),
            'classes': ('collapse',),
        }),
    )
    
    ordering = ('-started_at',)


@admin.register(MobType)
class MobTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'health', 'damage', 'speed', 'spawn_weight')
    list_editable = ('health', 'damage', 'speed', 'spawn_weight')
    search_fields = ('name',)
    ordering = ('name',)
    
    fieldsets = (
        (None, {
            'fields': ('name', 'sprite_key')
        }),
        ('Stats', {
            'fields': ('health', 'damage', 'speed', 'spawn_weight'),
        }),
    )