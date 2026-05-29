from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

class Band(models.Model):
    class Genre(models.TextChoices):
        HIP_HOP = 'HH'
        SYNTH_POP = "SP"
        ALTERNATIVE_ROCK = 'AR'

    name = models.fields.CharField(max_length=100)
    genre = models.fields.CharField(choices=Genre.choices,max_length=10)
    biography = models.fields.CharField(max_length=1000)
    year_formed = models.fields.IntegerField(validators=[MinValueValidator(1900), MaxValueValidator(2026)])
    active = models.fields.BooleanField(default=True)
    official_homepage = models.fields.URLField(null=True, blank=True)


    def __str__(self):
        return self.name


class Listing(models.Model):
    class Type(models.TextChoices):
        RECORDS = 'Records'
        CLOTHING = 'Clothing'
        POSTERS = 'Posters'
        MISCELLANEOUS = 'Miscellaneous'

    band = models.ForeignKey(Band, null=True, on_delete= models.SET_NULL)
    description = models.fields.CharField(max_length=200)
    sold = models.fields.BooleanField(default=True)
    year = models.fields.IntegerField(null=True)
    type = models.fields.CharField(choices=Type.choices,max_length=100)

    def __str__(self):
        return self.type