from django.db import models
from django.contrib.auth import models as auth_models

class User(auth_models.AbstractUser):
    phone = models.CharField(max_length=11, unique=True)
    email = models.EmailField(unique=True, blank=True)
    bio = models.TextField(blank=True)
    birth_date = models.DateField(null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profile_picture', null=True, blank=True)
