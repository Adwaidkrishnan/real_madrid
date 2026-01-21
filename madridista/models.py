from django.db import models
class Football(models.Model):
    name=models.CharField(max_length=100,unique=True)
    ranking=models.PositiveIntegerField()
    home_ground=models.CharField(max_length=100,unique=True)
    CATEGORY_OPTIONS=(
        ("laliga","laliga"),
        ("premier","premier"),
        ("seriea","seriea"),
        ("bundesliga","bundesliga"),
        ("others","others")
    )
    league=models.CharField(max_length=100,choices=CATEGORY_OPTIONS,default="others")
# Create your models here.
