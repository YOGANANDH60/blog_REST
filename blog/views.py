from django.shortcuts import render
from django.http import HttpResponse
from .models import Post
from .serializers import PostListSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated,IsAdminUser,AllowAny
from rest_framework import status,generics
from rest_framework.filters import SearchFilter,OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .permission import IsOwnerOrReadOnly,fornormal


def home(request):

    return HttpResponse("hello world")

# class post(APIView):
#     def get(self,request):
#         post = Post.objects.all()
#         serializers = PostListSerializer(post,many = True)
#         return Response(serializers.data,status=status.HTTP_200_OK)

class post(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostListSerializer
    filter_backends = [ DjangoFilterBackend,SearchFilter,OrderingFilter]
    filterset_fields = ['author__username']
    search_fields = ['title','content']
    ordering_fields = ['title']
    permission_classes = [fornormal]


    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class SinglePost(generics.RetrieveAPIView):
    queryset = Post.objects.all()
    serializer_class = PostListSerializer
    lookup_field = 'title'

class UserPost(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostListSerializer
    permission_classes = [IsOwnerOrReadOnly]

    
    def get_queryset(self):
        username = self.kwargs['username']
        return Post.objects.filter(author__username=username)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

class UserSinglePost(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostListSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'pk'


    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)

