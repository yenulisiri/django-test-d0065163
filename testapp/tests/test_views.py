from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.list_url = reverse('calculation-list')


    def test_get_endpoint(self):
        Calculation.objects.create(input1=5, input2=3, operation='add')
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['input1'], '5.0000000000')
        self.assertEqual(response.data[0]['input2'], '3.0000000000')
        self.assertEqual(response.data[0]['operation'], 'add')
        self.assertEqual(response.data[0]['result'], '8.0000000000')


    def test_post_endpoint(self):
        data = {'input1': 5, 'input2': 3, 'operation': 'add'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.input1, 5)
        self.assertEqual(calculation.input2, 3)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8)
    
    def test_post_endpoint_division_by_zero(self):
        data = {'input1': 5, 'input2': 0, 'operation': 'divide'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Calculation.objects.count(), 0)
        self.assertEqual(response.data, {'error': 'Division by zero is not allowed.'})

    def test_get_detail_endpoint(self):
        calculation = Calculation.objects.create(input1=10, input2=5, operation='subtract')
        detail_url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['input1'], '10.0000000000')
        self.assertEqual(response.data['input2'], '5.0000000000')
        self.assertEqual(response.data['operation'], 'subtract')
        self.assertEqual(response.data['result'], '5.0000000000')

    def test_put_endpoint(self):
        calculation = Calculation.objects.create(input1=2, input2=3, operation='multiply')
        detail_url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {'input1': 10, 'input2': 2, 'operation': 'divide'}
        response = self.client.put(detail_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        calculation.refresh_from_db()

        self.assertEqual(calculation.input1, 10)
        self.assertEqual(calculation.input2, 2)
        self.assertEqual(calculation.operation, 'divide')
        self.assertEqual(calculation.result, 5)

    def test_put_endpoint_not_found(self):
        detail_url = reverse('calculation-detail', kwargs={'pk': 999})
        data = {'input1': 10, 'input2': 2, 'operation': 'divide'}
        response = self.client.put(detail_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_endpoint(self):
        calculation = Calculation.objects.create(input1=2, input2=3, operation='multiply')
        detail_url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.delete(detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_delete_endpoint_not_found(self):
        detail_url = reverse('calculation-detail', kwargs={'pk': 999})
        response = self.client.delete(detail_url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)