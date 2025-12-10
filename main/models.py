from django.db import models

class Job(models.Model):
    title = models.CharField(max_length=100)
    company = models.CharField(max_length=100, blank=True)  
    location = models.CharField(max_length=100, blank=True) 
    description = models.TextField()
    requirements = models.TextField()
    salary_benefits = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title