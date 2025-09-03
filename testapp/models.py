from django.db import models
from django.contrib.auth.models import User

class Calculation(models.Model):
    input1 = models.DecimalField(max_digits=20, decimal_places=10)
    input2 = models.DecimalField(max_digits=20, decimal_places=10)
    operation = models.CharField(max_length=10, choices=[
        ('add', 'Addition'),
        ('subtract', 'Subtraction'),
        ('multiply', 'Multiplication'),
        ('divide', 'Division')
    ])
    result = models.DecimalField(max_digits=20, decimal_places=10, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.input1} {self.operation} {self.input2} = {self.result}"

    def save(self, *args, **kwargs):
        try:
            if self.operation == 'add':
                self.result = self.input1 + self.input2
            elif self.operation == 'subtract':
                self.result = self.input1 - self.input2
            elif self.operation == 'multiply':
                self.result = self.input1 * self.input2
            elif self.operation == 'divide':
                if self.input2 == 0:
                    raise ValueError("Division by zero is not allowed.")
                self.result = self.input1 / self.input2
        except ValueError as e:
            self.result = None  # Indicate error
            raise e
        super(Calculation, self).save(*args, **kwargs)