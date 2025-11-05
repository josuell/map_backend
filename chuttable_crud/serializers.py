from rest_framework import serializers
from .models import Chuttable


class ChuttableSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(required=False)

    class Meta:
        model = Chuttable
        fields = ['id', 'chuttable', 'sdp_brut', 'sdp_minus_25', 'shab', 'stationnement']

    def create(self, validated_data):
        # Extract the id if provided
        custom_id = validated_data.pop('id', None)

        # Create the instance with the custom id if provided
        if custom_id is not None:
            instance = Chuttable.objects.create(id=custom_id, **validated_data)
        else:
            instance = Chuttable.objects.create(**validated_data)

        return instance
