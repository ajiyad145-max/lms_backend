from rest_framework import serializers
from review_management import Review

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model=Review
        fields="__all__"
        read_only_fields=["student","course"]
