from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.valid_data = {
            'input1': 5,
            'input2': 3,
            'operation': 'add'
        }
        self.invalid_data = {
            'input1': 5,
            'input2': 0,
            'operation': 'divide'
        }
        self.valid_data_update = {
            'input1': 10,
            'input2': 2,
            'operation': 'multiply'
        }


    def test_serializer_valid_data(self):
        serializer = CalculationSerializer(data=self.valid_data)
        self.assertTrue(serializer.is_valid())
        validated_data = serializer.validated_data
        self.assertNotIn('result', validated_data)
        serializer.save()
        calculation = Calculation.objects.get(input1=5, input2=3, operation='add')
        self.assertEqual(calculation.result, 8)


    def test_serializer_invalid_data(self):
        serializer = CalculationSerializer(data=self.invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], "Division by zero is not allowed.")
    
    def test_serializer_update(self):
        calculation = Calculation.objects.create(
            input1=5,
            input2=3,
            operation='add',
        )
        serializer = CalculationSerializer(calculation, data=self.valid_data_update)
        self.assertTrue(serializer.is_valid())

        serializer.save()

        calculation.refresh_from_db()

        self.assertEqual(calculation.input1, 10)
        self.assertEqual(calculation.input2, 2)
        self.assertEqual(calculation.operation, 'multiply')
        self.assertEqual(calculation.result, 20)