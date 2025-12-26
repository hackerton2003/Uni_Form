from django.db import models

GENDER_CHOICES = [
    ('Male', 'Male'),
    ('Female', 'Female'),
]

DIVISION_CHOICES = [
    ('I', 'I'),
    ('II', 'II'),
    ('III', 'III'),
    ('IV', 'IV'),
]

class user(models.Model):
    full_name = models.CharField(max_length=255)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=50, blank=True)
    dob = models.DateField(blank=True, null=True)
    address = models.TextField(blank=True)
    form_iv_school = models.CharField(max_length=255, blank=True)
    form_iv_year = models.PositiveIntegerField(blank=True, null=True)
    index_number = models.CharField(max_length=100, blank=True)
    division = models.CharField(max_length=10, choices=DIVISION_CHOICES, blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True)
    course = models.CharField(max_length=255, blank=True)
    other_info = models.TextField(blank=True)  # stored as comma-separated values
    declaration = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name or "Unnamed applicant"
    