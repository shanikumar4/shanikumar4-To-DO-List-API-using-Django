from django.db import models
from django.contrib.auth.models import AbstractUser
import datetime


class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS=("username",)
    
    
    def __str__(self):
        return self.email
    


class Todolist(models.Model):
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=100)
    create_date = models.DateTimeField(auto_now_add=True)
    up_date = models.DateTimeField(null= True, blank=True)
    del_date = models.DateTimeField(null= True, blank=True)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    active = models.BooleanField(default=True)
    markToDone = models.BooleanField(default=False)
    
    
    def __str__(self):
        return self.title 

    


    
    