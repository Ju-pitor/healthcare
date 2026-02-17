from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from patients.views import PatientViewSet
from doctors.views import DoctorViewSet
from patients.views import PatientDoctorMappingViewSet

router = DefaultRouter()
router.register(r'patients', PatientViewSet, basename='patients')
router.register(r'doctors', DoctorViewSet, basename='doctors')
router.register(r'mappings', PatientDoctorMappingViewSet, basename='mappings')

urlpatterns = [
    path('admin/', admin.site.urls),

    # Authentication URLs
    path('api/auth/', include('user_auth.urls')),

    # API URLs from router
    path('api/', include(router.urls)),
]
