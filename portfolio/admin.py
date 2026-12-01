from django.contrib import admin

from .models import (
    Profile, Education, Skill, Project,
    Experience, ContactMessage
)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'title', 'email')
    search_fields = ('full_name', 'email')


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('institution', 'level', 'start_year', 'end_year')
    search_fields = ('institution', 'level')


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'level')
    search_fields = ('name',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'technologies')
    search_fields = ('name', 'technologies')


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('institution', 'position', 'start_date', 'end_date')
    search_fields = ('institution', 'position')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('visitor_name', 'visitor_email', 'subject', 'created_at')
    search_fields = ('visitor_name', 'visitor_email', 'subject')
    readonly_fields = ('created_at',)

