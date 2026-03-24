from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('Food', 'Food'),
        ('Travel', 'Travel'),
        ('Bills', 'Bills'),
        ('Shopping', 'Shopping'),
    ]
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    amount=models.FloatField()
    category=models.CharField(max_length=50,choices=CATEGORY_CHOICES)
    description=models.TextField()
    date=models.DateField(auto_now_add=True)
    
    def __str__ (self):
        return f"{self.category} - {self.amount}"
    

    