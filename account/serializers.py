from rest_framework import serializers
from .models import MyUser


class UserRegistrationSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(style={'input_type': 'password'}, write_only=True)

    class Meta:
        model = MyUser
        fields = ('email', 'name', 'tc', 'password', 'password2')
        extra_kwargs = {
            'password': {'write_only': True, 'style': {'input_type': 'password'}},
        }

    def validate(self, attrs):
        password = attrs.get('password')
        password2 = attrs.get('password2')
        if password != password2:
            raise serializers.ValidationError("Passwords do not match")
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')  # remove password2
        password = validated_data.pop('password')
        user = MyUser(**validated_data)
        user.set_password(password)  # hash password
        user.save()
        return user


class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField(max_length=255)
    password = serializers.CharField(max_length=128, write_only=True, style={'input_type': 'password'})


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = MyUser
        fields = ('name', 'email', 'tc')


class ChangePasswordSerializer(serializers.Serializer):
    old_password=serializers.CharField(max_length=128, write_only=True, style={'input_type': 'password'})

   
    password = serializers.CharField(max_length=128, write_only=True, style={'input_type': 'password'})
    password2 = serializers.CharField(max_length=128, write_only=True, style={'input_type': 'password'})



    def validate(self, attrs):

        old_password=attrs.get("old_password")

        

        password=attrs.get('password')
        password2=attrs.get('password2')
        user=self.context.get('user')
        check_old=user.check_password(old_password)

        if check_old is False:
            raise serializers.ValidationError("Old password is not correct")
        if password == old_password:
            raise serializers.ValidationError("New password cannot be the same as old password")    
        if password != password2:
            raise serializers.ValidationError("Passwords do not match")
        user.set_password(password)  # hash password
        user.save()
        return attrs

from django.utils.encoding import smart_str,force_bytes,DjangoUnicodeDecodeError
from django.utils.http import urlsafe_base64_decode,urlsafe_base64_encode
from django.contrib.auth.tokens import PasswordResetTokenGenerator
class SendPasswordEmailSendSerializer(serializers.Serializer):
    email = serializers.EmailField(max_length=255)

    class Meta:
        fields=["email"]

    def validate(self, attrs):

        email=attrs.get('email')

        if MyUser.objects.filter(email=email).exists():
            user=MyUser.objects.get(email=email)

            uid=urlsafe_base64_encode(force_bytes(user.id))
            print("encoded UID",uid)
            token=PasswordResetTokenGenerator().make_token(user)
            print("password reset token",token)

            link="http://localhost:3000/api/user/reset/"+uid+'/'+token

            print("passowrd reset Liknk",link)

            return attrs


            
        else:
            raise serializers.ValidationError("you are not register user")
        




    def create(self, validated_data):
        # Logic to send password reset email
        # This is just a placeholder; actual implementation will depend on your email backend
        return validated_data
        
