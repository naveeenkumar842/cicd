from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        # fields = ['id', 'title', 'content','updated_at', 'is_published']
        fields = ['id', 'title', 'content', 'created_at', 'updated_at', 'is_published']