from django.contrib import admin
# from django.contrib.auth.models import User
# from django.contrib.auth.admin import UserAdmin
from import_export.admin import ImportExportModelAdmin
from import_export import resources
from .models import LessonPlan, Staff, PageVisit


class LessonPlanResource(resources.ModelResource):
    class Meta:
        model = LessonPlan

@admin.register(LessonPlan)
class LessonPlanAdmin(ImportExportModelAdmin):
    resource_class = LessonPlanResource
    list_display = ('lesson_title', 'created_at', 'teacher_name', 'class_level', 'term')
    search_fields = ('lesson_title',)
    list_filter = ('created_at', 'class_level')

    # ✅ Auto-set user for admin-created records
    def save_model(self, request, obj, form, change):
        if not obj.user:
            obj.user = request.user
        super().save_model(request, obj, form, change)

    def get_readonly_fields(self, request, obj=None):
    	if not request.user.is_superuser:
    		return ['user']
    	return []

    def delete_model(self, request, obj):
        # Delete without triggering a success message
        obj.delete()

    def delete_queryset(self, request, queryset):
        # For bulk deletes: also suppress message
        queryset.delete()

# For staff cv

@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ("name", "title", "department")
    search_fields = ("name", "title", "department", "skills")


# --------------for visitors-------------
# admin.py

# admin.py

@admin.register(PageVisit)
class PageVisitAdmin(admin.ModelAdmin):
    list_display = ('ip_address', 'path', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('ip_address', 'path')







