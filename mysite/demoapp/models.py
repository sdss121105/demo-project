from django.db import models

# Create your models here.
class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_data = models.DateTimeField("date published")
    #Question it will be your table name
    #question_text, pub_date this is you column name