from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
   
    path('projects/', views.projects, name='projects'),
    path('skills/', views.skills, name='skills'),
    path('experience/', views.experience, name='experience'),
    path('education/', views.education, name='education'),
    path('projects/ajax/', views.projects_ajax, name='projects_ajax'),
    path('ajax/search-skills/', views.ajax_search_skills, name='ajax_search_skills'),

    # Delete URLs
    path('delete-project/<int:id>/', views.delete_project, name='delete_project'),
    path('delete-skill/<int:id>/', views.delete_skill, name='delete_skill'),
    path('delete-experience/<int:id>/', views.delete_experience, name='delete_experience'),
    path('delete-education/<int:id>/', views.delete_education, name='delete_education'),
]