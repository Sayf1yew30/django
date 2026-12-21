from django.shortcuts import render, get_object_or_404, redirect
from rest_framework import filters
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, CreateAPIView
from rest_framework.permissions import IsAuthenticatedOrReadOnly, AllowAny
from .models import POST
from .forms import PostForm
from .serializers import PostSerializer, RegisterSerializer

def bosh_sahifa(request):
    qidiruv = request.GET.get('q', '')
    if qidiruv:
        barcha_postlar = POST.objects.filter(sarlavha__icontains=qidiruv)
    else:
        barcha_postlar = POST.objects.all()
    return render(request, 'index.html', {'postlar': barcha_postlar, 'qidiruv': qidiruv})

def post_batafsil(request, pk):
    post = get_object_or_404(POST, pk=pk)
    return render(request, 'post_detail.html', {'post': post})

def post_yaratish(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)  # <-- request.FILES rasm uchun shart!
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'post_yaratish.html', {'form': form})

def post_tahrirlash(request, pk):
    post = get_object_or_404(POST, pk=pk)
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)  # <-- request.FILES qo'shildi
        if form.is_valid():
            form.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'post_yaratish.html', {'form': form})

def post_ochirish(request, pk):
    post = get_object_or_404(POST, pk=pk)
    if request.method == 'POST':
        post.delete()
        return redirect('home')
    return render(request, 'post_ochirish.html', {'post': post})

class PostListCreateAPI(ListCreateAPIView):
    queryset = POST.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['sarlavha', 'matn']

class PostDetailAPI(RetrieveUpdateDestroyAPIView):
    queryset = POST.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class RegisterAPI(CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]
