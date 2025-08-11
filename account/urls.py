
from django.urls import path
from .views import UserRegistrationView, UserLoginView, UserProfileView,UserCHangePassWordView,sendpasswordemailview
urlpatterns = [
    path('register/', UserRegistrationView.as_view(), name='user-registration'),
    path('login/', UserLoginView.as_view(), name='user-login'), 
    path('profile/',UserProfileView.as_view(),name="profile"),
    path("changepassword/", UserCHangePassWordView.as_view(), name="change-password"),

    path("send-reset-password-email/",sendpasswordemailview.as_view(),name="send-reset-password-email")
]