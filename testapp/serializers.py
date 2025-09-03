from rest_framework import serializers
from .models import Calculation
from django.contrib.auth.models import User

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'input1', 'input2', 'operation', 'result', 'created_at']
        read_only_fields = ['id', 'result', 'created_at']

    def validate(self, data):
        operation = data.get('operation')
        input2 = data.get('input2')

        if operation == 'divide' and input2 == 0:
            raise serializers.ValidationError("Division by zero is not allowed.")
        return data