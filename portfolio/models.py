from django.db import models

class Project(models.Model):
    CATEGORY_CHOICES = [
        ('Web', 'Web Development'),
        ('Mobile', 'Mobile App'),
        ('ML', 'Machine Learning'),
        ('Other', 'Other'),
    ]

    title = models.CharField(max_length=200)  
    description = models.TextField() 
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Other')
    link = models.URLField(blank=True, null=True)  
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    tech_stack = models.CharField(max_length=200, blank=True, null=True)  
    featured = models.BooleanField(default=False) 
    created_at = models.DateTimeField(auto_now_add=True)  
    updated_at = models.DateTimeField(auto_now=True) 

    def __str__(self):
        return self.title


class Skill(models.Model):
    LEVEL_CHOICES = [
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
        ('Expert', 'Expert'),
    ]
    name = models.CharField(max_length=100) 
    level = models.CharField(max_length=50, choices=LEVEL_CHOICES, default='Beginner')
    percentage = models.PositiveIntegerField(default=0, help_text="Skill proficiency in %") 

    def __str__(self):
        return f"{self.name} ({self.level})"


class Experience(models.Model):
    role = models.CharField(max_length=200)  
    company = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True) 
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True) 
    is_current = models.BooleanField(default=False) 

    def __str__(self):
        return f"{self.role} at {self.company}"


class Education(models.Model):
    degree = models.CharField(max_length=200)  
    institution = models.CharField(max_length=200)
    start_year = models.IntegerField(blank=True, null=True)
    end_year = models.IntegerField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} ({self.email})"
