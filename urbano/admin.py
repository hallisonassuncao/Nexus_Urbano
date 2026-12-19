from django.contrib import admin
from .models import Team, Request, WorkOrder, ActivityLog
@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ("protocol", "title", "category", "neighborhood", "priority", "status", "created_at")
    list_filter = ("status", "priority", "category")
    search_fields = ("protocol", "title", "neighborhood")
@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ("name", "specialty", "members", "active")
@admin.register(WorkOrder)
class WorkOrderAdmin(admin.ModelAdmin):
    list_display = ("title", "team", "scheduled_for", "status")
admin.site.register(ActivityLog)
