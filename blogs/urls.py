from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BlogViewSet

router = DefaultRouter()
router.register(r'blogs', BlogViewSet, basename='blogs')

urlpatterns = [
    path('v1/', include((router.urls, 'v1'), namespace='v1')),
    path('v2/', include((router.urls, 'v2'), namespace='v2')),
]
