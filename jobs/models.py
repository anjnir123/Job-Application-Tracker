from django.db import models

class Job(models.Model):
    STATUS_CHOICES = [
        ("APPLIED", "Applied"),
        ("SHORTLISTED", "Shortlisted"),
        ("INTERVIEW", "Interview"),
        ("ACCEPTED", "Accepted"),
        ("REJECTED", "Rejected"),]
    company = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="APPLIED"
    )
    applied_date = models.DateField()  # editable ✔️

    def __str__(self):
        return f"{self.company} - {self.role}"