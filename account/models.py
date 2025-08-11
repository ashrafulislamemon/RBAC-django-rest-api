from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser, PermissionsMixin

class MyUserManager(BaseUserManager):
    def create_user(self, email, name, tc, password=None):
        if not email:
            raise ValueError("Users must have an email address")

        email = self.normalize_email(email)
        user = self.model(
            email=email,
            name=name,
            tc=tc
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, name, tc, password=None):
        user = self.create_user(
            email=email,
            name=name,
            tc=tc,
            password=password
        )
        user.is_admin = True
        user.is_superuser = True  # superuser ফ্ল্যাগ অবশ্যই দিতে হবে
        user.is_staff = True      # স্টাফ ফ্ল্যাগও দিতে পারো, optional
        user.save(using=self._db)
        return user

class MyUser(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(
        verbose_name="email address",
        max_length=255,
        unique=True,
    )
    name = models.CharField(max_length=100, blank=True)
    tc = models.BooleanField(default=False, verbose_name="Terms and Conditions")
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)  # স্টাফ ফ্ল্যাগ মডেলে রাখো

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = MyUserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name", "tc"]

    def __str__(self):
        return self.email

    # permission method গুলো PermissionsMixin দিয়ে অনেকটাই handled হয়,
    # কিন্তু override করাও যেতে পারে যদি প্রয়োজন হয়

    def has_perm(self, perm, obj=None):
        return self.is_admin

    def has_module_perms(self, app_label):
        return True
