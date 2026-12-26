from django.contrib import admin
from .models import User

# Register your models here.

admin.site.register(User)

# {
#     "username": "john",
#     "email": "john@gmail.com",
#     "password": "john12345",
#     "password2": "john12345"
# }