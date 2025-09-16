from rest_framework import serializers
from .models import Blog

class BlogSerializerV1(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = ['id', 'title', 'content', 'author', 'created_at']
        read_only_fields = ['author', 'created_at']  # <-- this line is important

class BlogSerializerV2(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = ['id', 'title', 'content', 'category', 'tags', 'view_count', 'author', 'created_at']
        read_only_fields = ['author', 'created_at', 'view_count']
