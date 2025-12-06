from django.db import models


class Tovar(models.Model):
        img = models.ImageField(upload_to="media")
        karta_tolov = models.IntegerField()
        narhi = models.IntegerField()
        tafsifi = models.CharField(max_length=150)

        def __str__(self):
                return self.tafsifi
        

# Create your models here.
