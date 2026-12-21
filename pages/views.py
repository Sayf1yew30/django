from django.shortcuts import render, get_object_or_404, redirect
from .models import POST
from .forms import PostForm
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from .serializers import PostSerializer

class PostListCreateAPI(ListCreateAPIView):
    queryset = POST.objects.all()
    serializer_class = PostSerializer

# --- YANGI API KLASS ---
class PostDetailAPI(RetrieveUpdateDestroyAPIView):
    queryset = POST.objects.all()
    serializer_class = PostSerializer


def bosh_sahifa(request):
    barcha_postlar = POST.objects.all()
    return render(request, 'index.html', {'postlar': barcha_postlar})

def post_batafsil(request, pk):
    post = get_object_or_404(POST, pk=pk)
    return render(request, 'post_detail.html', {'post': post})

def post_yaratish(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'post_yaratish.html', {'form': form})

def post_tahrirlash(request, pk):
    post = get_object_or_404(POST, pk=pk)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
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
