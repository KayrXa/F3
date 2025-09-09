from django.db import models
from django.contrib.auth.models import User

class Akce(models.Model):
    nazev = models.CharField(max_length=200)
    popis = models.TextField()
    datum = models.DateField()
    cena = models.CharField(max_length=50)
    foto_url = models.URLField(blank=True)
    typ = models.CharField(max_length=50, default='běžná')
    kapacita = models.IntegerField(default=0)
    archivovana = models.BooleanField(default=False)

class Registrace(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    akce = models.ForeignKey(Akce, on_delete=models.CASCADE)

class Fotka(models.Model):
    akce = models.ForeignKey(Akce, on_delete=models.CASCADE)
    url = models.URLField()
    pozice = models.IntegerField(default=0)
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },