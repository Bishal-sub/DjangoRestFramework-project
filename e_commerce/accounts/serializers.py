from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import CustomUser


class RegisterSerializers(serializers.ModelSerializer):
    
    password = serializers.CharField(validators = [validate_password], write_only = True, required = True)
    confirm_pass = serializers.CharField(write_only = True, required = True)
    
    class Meta:
        model = CustomUser
        fields = ['username','first_name','last_name','address','email','password','confirm_pass']
        
    def validate(self, attrs):
        if attrs['password'] != attrs['confirm_pass']:
            raise serializers.ValidationError({'message': 'Please Enter same pass in both field'})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('confirm_pass')
        user = CustomUser.objects.create_user(**validated_data)
        return user
    
class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['username','first_name','last_name','address','email',]
        read_only_fields = ['username','email',]
