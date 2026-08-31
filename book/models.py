from django.db import models

# Create your models here.
class Author(models.Model):
    name=models.CharField(max_length=128)

class Books(models.Model):
    title=models.CharField(max_length=128)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    page_count=models.IntegerField()


