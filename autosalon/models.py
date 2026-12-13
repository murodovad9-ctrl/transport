from django.db import models

# Create your models here.
class Avtosalon(models.Model):
    nomi = models.CharField(max_length=150)
    manzil = models.CharField(max_length=255)
    tel = models.CharField(max_length=20)
    ochilgan_yil = models.IntegerField()

    def __str__(self):
        return self.nomi


class Transport(models.Model):
    avtosalon = models.ForeignKey(Avtosalon, on_delete=models.CASCADE)
    model_nomi = models.CharField(max_length=100)
    brend = models.CharField(max_length=100)
    narx = models.DecimalField(max_digits=12, decimal_places=2)
    yil = models.IntegerField()
    rang = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.brend} {self.model_nomi}"