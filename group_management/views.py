from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.contrib.auth.models import Group
from account.models import MyUser
from .serializers import (
    GroupSerializer, 
    UserGroupManageSerializer, 
    UserGroupListSerializer,
    GroupPermissionSerializer
)
from django.http import Http404


class IsSuperUser(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_superuser


class GroupListCreateView(APIView):
    permission_classes = [IsSuperUser]

    def get(self, request):
        groups = Group.objects.all()
        serializer = GroupSerializer(groups, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = GroupSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GroupDetailView(APIView):
    permission_classes = [IsSuperUser]

    def get_object(self, pk):
        try:
            return Group.objects.get(pk=pk)
        except Group.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        group = self.get_object(pk)
        serializer = GroupSerializer(group)
        return Response(serializer.data)

    def put(self, request, pk):
        group = self.get_object(pk)
        serializer = GroupSerializer(group, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        group = self.get_object(pk)
        group.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class AddUserToGroupView(APIView):
    permission_classes = [IsSuperUser]

    def post(self, request):
        serializer = UserGroupManageSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            group = serializer.validated_data['group']
            user.groups.add(group)
            return Response({"detail": "User added to group successfully"})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class RemoveUserFromGroupView(APIView):
    permission_classes = [IsSuperUser]

    def post(self, request):
        serializer = UserGroupManageSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            group = serializer.validated_data['group']
            user.groups.remove(group)
            return Response({"detail": "User removed from group successfully"})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserGroupListView(APIView):
    permission_classes = [IsSuperUser]

    def get(self, request):
        users = MyUser.objects.all()
        serializer = UserGroupListSerializer(users, many=True)
        return Response(serializer.data)


class AssignPermissionsToGroupView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request):
        serializer = GroupPermissionSerializer(data=request.data)
        if serializer.is_valid():
            group = serializer.validated_data['group']
            permissions_list = serializer.validated_data['permissions']
            group.permissions.set(permissions_list)
            return Response({"detail": "Permissions assigned successfully"})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
