from django.contrib import admin
from .models import Task, Subject

admin.site.register(Subject)


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'user',
        'priority',
        'completed',
        'deadline'
    )

    list_filter = (
        'priority',
        'completed'
    )

    search_fields = ('title',)