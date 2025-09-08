# from django.contrib import admin
# from users.models import CustomUser
# from django.contrib.auth.admin import UserAdmin
# from django.utils.translation import gettext_lazy as _

# # Register your models here.
# class CustomUserAdmin(UserAdmin):
#     model = CustomUser
#     list_display = ["email", "username", "is_staff", "is_active", "is_student", "is_instructor"]
#     fieldsets = UserAdmin.fieldsets + (
#         (None, {"fields": ("is_student", "is_instructor")}),
#     )
#     add_fieldsets = UserAdmin.add_fieldsets + (
#         (None, {"fields": ("is_student", "is_instructor")}),
#     )

# admin.site.register(CustomUser, CustomUserAdmin)
