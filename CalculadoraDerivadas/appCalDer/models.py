from django.db import models

# Create your models here.

class User(models.Model):
    user_name = models.CharField(max_length=20)

    registration_date = models.DateTimeField("date published")


class user_data(models.Model):
    question = models.ForeignKey(User, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)