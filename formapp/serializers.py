from rest_framework import serializers
from .models import FormEntry

class FormEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = FormEntry
        fields = ['id', 'entry_data', 'status', 'delete_status', 'created_by', 'created_date', 'updated_date']

    def to_representation(self, instance):
      
        representation = super().to_representation(instance)
        data = representation.pop('entry_data', {})
        
        # Merge metadata into the main object
        merged_data = {
            '_rowId': representation['id'],
            '_isDraft': representation['status'] == 0,
            'created_by': representation['created_by'],
            'created_date': representation['created_date'],
            'updated_date': representation['updated_date'],
            'status': representation['status'],
            **data  # Unpack form inputs
        }
        return merged_data