from rest_framework import viewsets, permissions, throttling
from rest_framework.versioning import URLPathVersioning
from .models import Blog
from .serializers import BlogSerializerV1, BlogSerializerV2

class PostThrottle(throttling.UserRateThrottle):
    scope = 'post'

class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all()
    permission_classes = [permissions.IsAuthenticated]
    versioning_class = URLPathVersioning
    throttle_classes = [PostThrottle]

    def get_serializer_class(self):
        if self.request.version == 'v2':
            return BlogSerializerV2
        return BlogSerializerV1

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
