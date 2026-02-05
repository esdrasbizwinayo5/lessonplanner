from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect  # 👈 Add this

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('lessonplanner.urls')),
    path('', lambda request: redirect('lessonplanner:create_lesson_plan')),  # 👈 Redirect root URL
    path('', include('django.contrib.auth.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

admin.site.site_header = 'Lessonplanner Admin Panel'
admin.site.site_title = 'Lessonplanner Admin'
