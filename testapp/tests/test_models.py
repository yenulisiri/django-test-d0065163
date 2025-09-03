from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            input1=5,
            input2=3,
            operation='add',
            result=8  # Manually set, auto calculation is tested separately
        )
        self.assertEqual(calculation.input1, 5)
        self.assertEqual(calculation.input2, 3)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8)

    def test_model_validation(self):
        with self.assertRaises(ValueError) as context:
            Calculation.objects.create(
                input1=5,
                input2=0,
                operation='divide'
            )

        self.assertEqual(str(context.exception), "Division by zero is not allowed.")


    def test_model_methods(self):
        calculation = Calculation.objects.create(
            input1=5,
            input2=3,
            operation='add'
        )
        self.assertEqual(calculation.result, 8) # Addition
        self.assertEqual(str(calculation), "5.0000000000 add 3.0000000000 = 8.0000000000")

        calculation = Calculation.objects.create(
            input1=5,
            input2=3,
            operation='subtract'
        )
        self.assertEqual(calculation.result, 2)

        calculation = Calculation.objects.create(
            input1=5,
            input2=3,
            operation='multiply'
        )
        self.assertEqual(calculation.result, 15)

        calculation = Calculation.objects.create(
            input1=6,
            input2=3,
            operation='divide'
        )
        self.assertEqual(calculation.result, 2)

        with self.assertRaises(ValueError):
            Calculation.objects.create(input1=5, input2=0, operation='divide')