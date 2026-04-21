from django.db import models

# Create your models here.
class Employe(models.Model):
    
    name = models.CharField(max_length=100)
    email = models.EmailField()
    poste = models.CharField(max_length=100)
    salaire = models.DecimalField(max_digits=10, decimal_places=2)          #2 chiffres apres la virgule
    
    def __str__(self):
        return f"{self.name}"
    