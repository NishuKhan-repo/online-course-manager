from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('instructor', 'Instructor'),
        ('staff', 'Staff'),
        ('superuser', 'Superuser'),
    )

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices = ROLE_CHOICES, default='student')
    is_student = models.BooleanField(default=False)
    is_instructor = models.BooleanField(default=False)


    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    

    def __str__(self):
        return self.username
    

class Profile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    bio = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='profile_pics/', default='default.png')

    def __str__(self):
        return f"{self.user.username}'s Profile"