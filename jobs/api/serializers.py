from rest_framework import serializers
from ..models import Job


class JobCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Job
        fields = ("id", "payload", "status")
        read_only_fields = (
            "id",
            "status",
        )

class JobSerializer(serializers.ModelSerializer):

    class Meta:
        model = Job
        fields = [
            "id",
            "status",
            "result",
            "error",
            "created_at",
        ]