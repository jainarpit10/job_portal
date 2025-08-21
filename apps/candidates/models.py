from django.db import models
from django.contrib.auth.models import AbstractBaseUser,BaseUserManager, PermissionsMixin

class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email is required")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)   # hashes password
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(email, password, **extra_fields)



class User(AbstractBaseUser):
    email = models.EmailField(db_index=True, max_length=100, unique=True)
    username = models.CharField(max_length=200,unique=True)
    full_name = models.CharField(max_length=200, blank=True, null=True)
    gender = models.CharField(max_length=10, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    mobile_number = models.CharField(db_index=True, max_length=20, blank=True, null=True)
    password = models.CharField(max_length=128, blank=True, null=True)

    city = models.CharField(max_length=255, blank=True, null=True)
    state = models.CharField(max_length=255, blank=True, null=True)
    country = models.CharField(max_length=255, blank=True, null=True)
    country_code = models.CharField(max_length=5, blank=True, null=True)

    social_type = models.CharField(max_length=128, blank=True, null=True)
    social_id = models.TextField(blank=True, null=True)

    device_type = models.CharField(max_length=500, blank=True, null=True)
    device_token = models.TextField(blank=True, null=True)

    created_at = models.DateField(auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    login_as = models.CharField(
        max_length=32,
        choices=[('candidate', 'candidate'), ('recruiter', 'recruiter')],
        default='candidate'
    )

    # Django auth required fields
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    
    def has_perm(self, perm, obj=None):
        "Does the user have a specific permission?"
        # Simplest possible answer: Yes, always
        return True

    def has_module_perms(self, app_label):
        "Does the user have permissions to view the app `app_label`?"
        # Simplest possible answer: Yes, always
        return True
    
    class Meta:
        db_table = "users"

    def __str__(self):
        return self.email
    




