from django.db import models
from django.contrib.auth.models import User
from recipie.models import Recipe

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    saved_recipes = models.ManyToManyField(Recipe, blank=True)

    def __str__(self):
        return f"Profil {self.user.username}"
