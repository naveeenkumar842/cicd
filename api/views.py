
from django.http import HttpResponse,JsonResponse

from .models import *
from .serializers import *
from rest_framework import generics
from rest_framework import viewsets
from django.shortcuts import render, get_object_or_404


def home(request):
    post=Post.objects.count()
    return JsonResponse({"count":post})


class PostListView(generics.ListAPIView):
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer



class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer


def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    data = [
        {
            'id': p.id,
            'title': p.title,
            'content': p.content,
            'created_at': p.created_at.isoformat(),
            'updated_at': p.updated_at.isoformat(),
            'is_published': p.is_published,
        }
        for p in posts
    ]
    return JsonResponse({'posts': data, 'count': len(data)})




def post_list(request):
    posts = Post.objects.filter(is_published=True).order_by('-created_at')
    return render(request, 'api/post_list.html', {'posts': posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'api/post_detail.html', {'post': post})