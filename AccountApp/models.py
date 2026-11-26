from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone


def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError("La date de naissance doit être antérieure à aujourd'hui")


# Create your models here.
class User(AbstractUser):
    pass


class Speciality(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Doctor(User):
    license_number = models.CharField(
        max_length=6, unique=True, validators=[MinLengthValidator(6)]
    )
    phone_number = models.CharField(
        max_length=8, unique=True, validators=[RegexValidator(regex=(r"^\d{8}$"), message="num tel non valide")]
    )
    specialities = models.ManyToManyField(Speciality, related_name="doctors")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Patient(User):
    national_id = models.CharField(
        max_length=8, unique=True, validators=[RegexValidator(regex=(r"^\d{8}$"), message="num CIN non valide")]
    )
    phone_number = models.CharField(
        max_length=8, validators=[RegexValidator(regex=(r"^\d{8}$"), message="num tel non valide")]
    )
    birth_date = models.DateField(validators=[validate_past_date])

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
