from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('reuben.urls')),
    path('users/', include('users.urls')),
    # path('fourapp/', 'fourapp.site.urls'),
]
