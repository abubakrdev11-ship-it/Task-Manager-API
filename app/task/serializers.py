from rest_framework import serializers
from .models import Task
from django.core.validators import MinLengthValidator

class TaskSerializer(serializers.ModelSerializer):
    owner_email = serializers.ReadOnlyField(source='owner.email')
    title = serializers.CharField(validators=[MinLengthValidator(3)])

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'status', 'priority', 'created_at', 'updated_at', 'owner', 'owner_email']
        read_only_fields = ['id', 'created_at', 'updated_at', 'owner', 'owner_email']

    def validate(self, data):
        if not self.instance and data.get("status") == "done":
            raise serializers.ValidationError({"status": "Task cannot be done on creation"})
        return data