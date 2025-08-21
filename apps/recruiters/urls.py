# apps/recruiters/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import  JobPostViewSet,RecruiterApplicantsView

router = DefaultRouter()
router.register("job-posting", JobPostViewSet, basename="job-post")  

urlpatterns = [
    path("", include(router.urls)),
    path("my-applicants/", RecruiterApplicantsView.as_view(), name="my-applicants")
]