from django.db import models


class Hero(models.Model):
    name = models.CharField(max_length=100)
    hero_class = models.CharField(max_length=50)  
    power = models.IntegerField(default=100)       
    level = models.IntegerField(default=1)         

    def __str__(self):
        return f"{self.name} ({self.hero_class})"
