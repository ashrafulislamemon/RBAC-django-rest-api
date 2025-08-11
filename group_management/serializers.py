from rest_framework import serializers
from django.contrib.auth.models import Group,Permission
from account.models import MyUser

class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ['id', 'name']


class UserGroupManageSerializer(serializers.Serializer):
    user_id = serializers.IntegerField()
    group_id = serializers.IntegerField()

    def validate(self, data):
        try:
            data['user'] = MyUser.objects.get(id=data['user_id'])
        except MyUser.DoesNotExist:
            raise serializers.ValidationError("User not found")

        try:
            data['group'] = Group.objects.get(id=data['group_id'])
        except Group.DoesNotExist:
            raise serializers.ValidationError("Group not found")
        return data


class UserGroupListSerializer(serializers.ModelSerializer):
    groups = serializers.StringRelatedField(many=True)

    class Meta:
        model = MyUser
        fields = ['id', 'username', 'groups']





#-------------------------------------------------------------------------------



class GroupPermissionSerializer(serializers.Serializer):
    group_id = serializers.IntegerField()
    permission_ids = serializers.ListField(
        child=serializers.IntegerField()
    )

    def validate(self, data):
        try:
            data['group'] = Group.objects.get(id=data['group_id'])
        except Group.DoesNotExist:
            raise serializers.ValidationError("Group not found")

        permissions = Permission.objects.filter(id__in=data['permission_ids'])
        if permissions.count() != len(data['permission_ids']):
            raise serializers.ValidationError("One or more permissions not found")

        data['permissions'] = permissions
        return data
