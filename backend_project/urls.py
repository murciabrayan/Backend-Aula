from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse, JsonResponse
from django.views.static import serve
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from django.conf import settings
from django.urls import re_path

# Importaciones
from accounts.views_profile import user_profile, change_password
from accounts.views import (
    complete_initial_password,
    CustomTokenObtainPairView,
    UserViewSet,
    StudentProfileViewSet,
    TeacherProfileViewSet,
)
from accounts.views_data_policy import (
    data_policy_status,
    accept_data_policy,
    update_data_policy_signature,
)
from accounts.views_password_reset import (
    forgot_password,
    reset_password,
)
from accounts.views_google import google_login

from courses.views import CourseViewSet, SubjectViewSet, AreaViewSet

# Routers
router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'students', StudentProfileViewSet)
router.register(r'teachers', TeacherProfileViewSet)
router.register(r'courses', CourseViewSet)
router.register(r'subjects', SubjectViewSet)
router.register(r'areas', AreaViewSet)


def root_status(request):
    # Endpoint publico de salud. NO debe exponer datos de usuarios ni
    # detalles internos (version, errores de BD) por privacidad/seguridad.
    payload = {
        'status': 'ok',
        'service': 'proyecto-aula-backend',
        'message': 'Backend activo',
    }
    # Confirma que el despliegue cargó la configuración de sesiones del aula.
    released_grades = getattr(settings, 'AULA_RELEASED_SUBJECTS_BY_GRADE', None)
    if released_grades:
        payload['aula'] = 'ok'
        payload['aula_grados'] = len(released_grades)
    return JsonResponse(payload)


def serve_media_file(request, path):
    if request.method == 'OPTIONS':
        response = HttpResponse(status=204)
    else:
        response = serve(request, path, document_root=settings.MEDIA_ROOT)

    origin = request.headers.get('Origin')
    allowed_origins = {settings.FRONTEND_URL, *settings.CORS_ALLOWED_ORIGINS}

    if origin and origin in allowed_origins:
        response['Access-Control-Allow-Origin'] = origin
        response['Vary'] = 'Origin'
        response['Access-Control-Allow-Methods'] = 'GET, HEAD, OPTIONS'
        response['Access-Control-Allow-Headers'] = 'Content-Type, Authorization, Range'

    return response


urlpatterns = [
    path('', root_status, name='root_status'),
    path('admin/', admin.site.urls),

    # Perfil
    path('api/profile/', user_profile, name='user_profile'),
    path('api/change-password/', change_password, name='change_password'),
    path('api/complete-initial-password/', complete_initial_password, name='complete_initial_password'),
    path('api/data-policy/', data_policy_status, name='data_policy_status'),
    path('api/data-policy/accept/', accept_data_policy, name='accept_data_policy'),
    path('api/data-policy/update-signature/', update_data_policy_signature, name='update_data_policy_signature'),

    # JWT
    path('api/token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Google login
    path('api/auth/google/', google_login, name='google_login'),

    # API routers
    path('api/', include(router.urls)),

    # Password reset
    path('api/password-reset/', forgot_password, name='forgot_password'),
    path('api/password-reset/<uidb64>/<token>/', reset_password, name='reset_password'),

    # Assignments
    path('api/', include('assignments.urls')),

    # Notifications
    path('api/', include('notifications.urls')),

    # Calendar
    path('api/calendar/', include('calendar_app.urls')),

    # Boletines
    path('api/report-cards/', include('report_cards.urls')),

    # ASISTENCIA
    path('api/', include('attendance.urls')),
    
    # Alertas
    path('api/academic-alerts/', include('academic_alerts.urls')),

    # Landing content
    path('api/landing/', include('landing_content.urls')),
    path('api/aula/', include('interactive_classroom.urls')),

    # Permission letters
    path('api/', include('permission_letters.urls')),
]

urlpatterns += [
    re_path(
        rf"^{settings.MEDIA_URL.lstrip('/')}(?P<path>.*)$",
        serve_media_file,
    ),
]
