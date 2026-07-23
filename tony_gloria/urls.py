from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from tony_gloria import settings

urlpatterns = [
    path('', include('wedding.urls')),
    path('admin/', admin.site.urls),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = 'wedding.views.page_not_found'