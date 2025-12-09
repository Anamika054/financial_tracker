from django.db import models
from django.contrib.auth.models import User

# Requirements: "Manage Transactions: User can add new income or expense records" 
class Transaction(models.Model):
    TRANSACTION_TYPES = (
        ('income', 'Income'),
        ('expense', 'Expense'),
    )
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    # Fields specified: amount, date, and category 
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100) # e.g., Salary, Food
    description = models.TextField(blank=True, null=True)
    date = models.DateField()
    type = models.CharField(max_length=7, choices=TRANSACTION_TYPES)

    def __str__(self):
        return f"{self.type} - {self.category} - {self.amount}"

# Requirements: "Manage Goals: User can create a savings goal with a target amount and a deadline" 
class SavingsGoal(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    target_amount = models.DecimalField(max_digits=10, decimal_places=2)
    deadline = models.DateField()
    
    def __str__(self):
        return self.name
