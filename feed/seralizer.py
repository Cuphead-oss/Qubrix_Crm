from rest_framework import serializers
from .models import EnquiryStatus,CustomEnquiry

class Enquiry_Seralizer(serializers.ModelSerializer):
    class CustomerReadonly(serializers.ModelSerializer):
        class Meta:
            model=CustomEnquiry
            fields='__all__'
    enquiry_models_full=CustomerReadonly(source="enquiry_models",read_only=True)
    class Meta:
        model=EnquiryStatus
        fields=['enquiry_models_full','status','assigned_to','assigned_by']