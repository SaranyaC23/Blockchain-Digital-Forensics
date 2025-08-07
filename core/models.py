from django.db import models
from django.contrib.auth.models import User
# models.py (example structure)
from django.urls import reverse
from django.urls import reverse

class WhatWeDo(models.Model):
    title = models.CharField(max_length=100)
    icon = models.CharField(max_length=10, default="📊")
    description = models.TextField()

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("what_we_do_detail", args=[self.pk])

class OfferingType(models.Model):
    name = models.CharField(max_length=50)  # B2B, B2C, B2B2C

    def __str__(self):
        return self.name

class OfferingItem(models.Model):
    type = models.ForeignKey(OfferingType, on_delete=models.CASCADE, related_name='items')
    title = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.title

class PricingPlan(models.Model):
    name = models.CharField(max_length=100)
    tagline = models.CharField(max_length=255, blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)

class Feature(models.Model):
    pricing_plan = models.ForeignKey(PricingPlan, related_name='features', on_delete=models.CASCADE)
    description = models.CharField(max_length=255)


class Resource(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    image = models.ImageField(upload_to='resources/', blank=True, null=True)
    is_deleted = models.BooleanField(default=False)
    published = models.BooleanField(default=True)

class Newsletter(models.Model):
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.email
