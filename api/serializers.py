from rest_framework import serializers 
from api.models import Company,Employee

class CompanySerializers(serializers.HyperlinkedModelSerializer):
    #company_id=serializers.ReadOnlyField() #Can only read and not update
    class Meta:
        model= Company
        fields= "__all__"
        
class EmployeeSerializers(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=Employee
        fields="__all__"
        