from django.contrib import admin
from .models import Project, Skill, Experience, Education, ContactMessage


class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'tech_stack', 'featured', 'created_at')
   


class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'level', 'percentage')
 


class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('role', 'company', 'start_date', 'end_date', 'is_current')
  


class EducationAdmin(admin.ModelAdmin):
    list_display = ('degree', 'institution', 'start_year', 'end_year')
    

class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
  


admin.site.register(Project, ProjectAdmin)
admin.site.register(Skill, SkillAdmin)
admin.site.register(Experience, ExperienceAdmin)
admin.site.register(Education, EducationAdmin)
admin.site.register(ContactMessage, ContactMessageAdmin)
