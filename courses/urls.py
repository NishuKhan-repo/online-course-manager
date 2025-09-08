
from django.urls import path
from . import views

urlpatterns = [
    path("", views.instructor_dashboard, name="instructor_dashboard"),
    
    # path("", include("courses.urls")),  # Include the courses app URLs
]