from rest_framework import serializers

class EmployeeSerialier(serializers.Serializer):
    emp_id = serializers.IntegerField()
    name = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    department = serializers.CharField(max_length=50)


class EmployeeUpdateSerializer(EmployeeSerialier):

    designation = serializers.CharField(max_length=50)

    def validate_designation(self, value):
        if value.lower() == "intern":
            raise serializers.ValidationError("Intern cannot update details")
        return value

