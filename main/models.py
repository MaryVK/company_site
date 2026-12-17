from django.db import models


class Employee:
    def __init__(self, name, lastname, appointment, experience, salary):
        self.name = name
        self.lastname = lastname
        self.appointment = appointment
        self.experience = experience
        self.salary = salary




class Department(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=100)
    head_name = models.CharField(max_length=100)
    beds_count = models.IntegerField()


class Equipment(models.Model):
    title = models.CharField(max_length=150)
    manufacturer = models.CharField(max_length=100)
    branch_city = models.CharField(max_length=100)
    install_year = models.IntegerField()


class PatientReview(models.Model):
    author_name = models.CharField(max_length=100)
    country = models.CharField(max_length=80)
    rating = models.IntegerField()
    comment = models.TextField()


class ConsultationRequest(models.Model):
    patient_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=30)
    branch_city = models.CharField(max_length=100)
    problem = models.TextField()


class ClinicalTrial(models.Model):
    title = models.CharField(max_length=150)
    direction = models.CharField(max_length=100)
    lead_doctor = models.CharField(max_length=100)
    patients_limit = models.IntegerField()