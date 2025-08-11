from django.urls import path
from .views import (
    GroupListCreateView,
    GroupDetailView,
    AddUserToGroupView,
    RemoveUserFromGroupView,
    UserGroupListView,
    AssignPermissionsToGroupView
)

urlpatterns = [
    path('groups/', GroupListCreateView.as_view(), name='group-list-create'),
    path('groups/<int:pk>/', GroupDetailView.as_view(), name='group-detail'),
    path('groups/add-user/', AddUserToGroupView.as_view(), name='add-user-to-group'),
    path('groups/remove-user/', RemoveUserFromGroupView.as_view(), name='remove-user-from-group'),
    path('groups/user-list/', UserGroupListView.as_view(), name='user-group-list'),
    path('groups/assign-permissions/', AssignPermissionsToGroupView.as_view(), name='assign-permissions-to-group'),
]
