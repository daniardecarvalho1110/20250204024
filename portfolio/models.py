from django.db import models


class Profile(models.Model):
    full_name = models.CharField(max_length=150)
    title = models.CharField(max_length=150)
    introduction = models.TextField()
    biography = models.TextField(blank=True)
    birth_date = models.DateField(null=True, blank=True)
    birth_place = models.CharField(max_length=120, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    photo = models.ImageField(upload_to='profile/', blank=True, null=True)

    def __str__(self):
        return self.full_name


class Education(models.Model):
    institution = models.CharField(max_length=180)
    level = models.CharField(max_length=100)
    start_year = models.PositiveIntegerField()
    end_year = models.PositiveIntegerField(null=True, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['-start_year']

    def __str__(self):
        return f'{self.institution} - {self.level}'


class Skill(models.Model):
    name = models.CharField(max_length=100)
    level = models.CharField(max_length=50, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Project(models.Model):
    name = models.CharField(max_length=180)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    technologies = models.CharField(max_length=250)
    project_link = models.URLField(blank=True)

    def __str__(self):
        return self.name


class Experience(models.Model):
    institution = models.CharField(max_length=180)
    position = models.CharField(max_length=120)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f'{self.position} - {self.institution}'


class ContactMessage(models.Model):
    visitor_name = models.CharField(max_length=120)
    visitor_email = models.EmailField()
    subject = models.CharField(max_length=180)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.subject} - {self.visitor_name}'

