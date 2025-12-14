from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import Project, Skill, Experience, Education
from .forms import ProjectForm, SkillForm, ExperienceForm, EducationForm, ContactForm

# Home page
def home(request):
    projects = Project.objects.all()
    skills = Skill.objects.all()
    experiences = Experience.objects.all().order_by('-start_date')
    education = Education.objects.all().order_by('-start_year')

    return render(request, "portfolio/home.html", {
        "projects": projects,
        "skills": skills,
        "experiences": experiences,
        "education": education
    })


# Add data page
def add_data(request):
    if request.method == "POST":
        project_form = ProjectForm(request.POST, request.FILES)
        skill_form = SkillForm(request.POST)
        exp_form = ExperienceForm(request.POST)
        edu_form = EducationForm(request.POST)

        if project_form.is_valid():
            project_form.save()
        if skill_form.is_valid():
            skill_form.save()
        if exp_form.is_valid():
            exp_form.save()
        if edu_form.is_valid():
            edu_form.save()

        return redirect('add_data')

    else:
        project_form = ProjectForm()
        skill_form = SkillForm()
        exp_form = ExperienceForm()
        edu_form = EducationForm()

    projects = Project.objects.all()
    skills = Skill.objects.all()
    experiences = Experience.objects.all()
    education = Education.objects.all()

    return render(request, "portfolio/add_data.html", {
        'project_form': project_form,
        'skill_form': skill_form,
        'exp_form': exp_form,
        'edu_form': edu_form,
        'projects': projects,
        'skills': skills,
        'experiences': experiences,
        'education': education,
    })


# Delete functions
def delete_project(request, id):
    project = get_object_or_404(Project, id=id)
    project.delete()
    return redirect('add_data')

def delete_skill(request, id):
    skill = get_object_or_404(Skill, id=id)
    skill.delete()
    return redirect('add_data')

def delete_experience(request, id):
    exp = get_object_or_404(Experience, id=id)
    exp.delete()
    return redirect('add_data')

def delete_education(request, id):
    edu = get_object_or_404(Education, id=id)
    edu.delete()
    return redirect('add_data')


# Contact page
def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ContactForm()
    return render(request, "portfolio/contact.html", {"form": form})

from django.template.loader import render_to_string
from django.http import HttpResponse

def projects_ajax(request):
    query = request.GET.get('q', '')
    page_number = request.GET.get('page')
    
    projects_list = Project.objects.all().order_by('-id')
    if query:
        projects_list = projects_list.filter(title__icontains=query) | projects_list.filter(description__icontains=query)

    paginator = Paginator(projects_list, 3)
    projects_page = paginator.get_page(page_number)

    return render(request, 'portfolio/projects_list.html', {
        'projects': projects_page,
        'search_query': query,
    })


# Projects page with server-side search
from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from .models import Project
from .forms import ProjectForm

def projects(request):
    # Form for adding new project
    project_form = ProjectForm(request.POST or None, request.FILES or None)

    # All projects, latest first
    projects_list = Project.objects.all().order_by('-id')

    # Server-side search
    query = request.GET.get('q', '')
    if query:
        projects_list = projects_list.filter(title__icontains=query) | projects_list.filter(description__icontains=query)

    # Pagination: 3 projects per page
    paginator = Paginator(projects_list, 3)
    page_number = request.GET.get('page')
    projects_page = paginator.get_page(page_number)

    # Save project form
    if request.method == "POST" and 'save_project' in request.POST:
        if project_form.is_valid():
            project_form.save()
            return redirect('projects')

    context = {
        'project_form': project_form,
        'projects': projects_page,
        'active_page': 'projects',
        'search_query': query,  # retain search text in template
    }
    return render(request, 'portfolio/projects.html', context)




from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Project

def ajax_project_search(request):
    query = request.GET.get('q', '').strip()
    projects = Project.objects.all().order_by('-id')

    if query:
        projects = projects.filter(title__icontains=query)

    paginator = Paginator(projects, 3)
    page_number = request.GET.get('page')
    projects_page = paginator.get_page(page_number)

    return render(request, 'portfolio/projects_list.html', {'projects': projects_page})




# Skills page
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.core.paginator import Paginator
from .models import Skill
from .forms import SkillForm

# Main Skills Page
def skills(request):
    skill_form = SkillForm(request.POST or None)
    skills_list = Skill.objects.all().order_by('-id')

    # Normal search (for when page first loads)
    query = request.GET.get('q', '')
    if query:
        skills_list = skills_list.filter(name__icontains=query)

    # Pagination: 3 skills per page
    paginator = Paginator(skills_list, 3)
    page_number = request.GET.get('page')
    skills_page = paginator.get_page(page_number)

    # Handle Add Skill form submission
    if request.method == "POST" and 'save_skill' in request.POST:
        if skill_form.is_valid():
            skill_form.save()
            return redirect('skills')

    context = {
        'skill_form': skill_form,
        'skills': skills_page,
        'active_page': 'skills',
        'search_query': query,
    }
    return render(request, 'portfolio/skills.html', context)


# AJAX Live Search View
def ajax_search_skills(request):
    query = request.GET.get('q', '')
    skills_list = Skill.objects.filter(name__icontains=query).order_by('-id')

    paginator = Paginator(skills_list, 3)
    page_number = request.GET.get('page')
    skills_page = paginator.get_page(page_number)

    # Render only the skill list part as HTML
    html = render_to_string('portfolio/skills_list.html', {'skills': skills_page})
    return JsonResponse({'html': html})

     



# Experience page
def experience(request):
    experience_form = ExperienceForm(request.POST or None)
    experiences_list = Experience.objects.all().order_by('-id')

    paginator = Paginator(experiences_list, 3)
    page_number = request.GET.get('page')
    experiences_page = paginator.get_page(page_number)

    if request.method == "POST" and 'save_experience' in request.POST:
        if experience_form.is_valid():
            experience_form.save()
            return redirect('experience')

    context = {
        'experience_form': experience_form,
        'experiences': experiences_page,
        'active_page': 'experience',
    }
    return render(request, 'portfolio/experience.html', context)


# Education page
def education(request):
    education_form = EducationForm(request.POST or None)
    education_list = Education.objects.all().order_by('-id')

    paginator = Paginator(education_list, 3)
    page_number = request.GET.get('page')
    education_page = paginator.get_page(page_number)

    if request.method == "POST" and 'save_education' in request.POST:
        if education_form.is_valid():
            education_form.save()
            return redirect('education')

    context = {
        'education_form': education_form,
        'education': education_page,
        'active_page': 'education',
    }
    return render(request, 'portfolio/education.html', context)
