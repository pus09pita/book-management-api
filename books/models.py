from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    category = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    published_date = models.DateField()

    class Meta:
        ordering = ['title']

    def __str__(self):
        return f"{self.title} by {self.author}"
