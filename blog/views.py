from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Blog

def blog_list(request):
    blogs = Blog.objects.all().order_by('-created_at')
    return render(request, 'blog/blog_list.html', {'blogs': blogs})

def blog_detail(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    return render(request, 'blog/blog_detail.html', {'blog': blog})

@login_required
def blog_create(request):
    if request.method == 'POST':
        Blog.objects.create(
            author=request.user,
            title=request.POST['title'],
            content=request.POST['content'],
            image=request.FILES.get('image')
        )
        return redirect('blog_list')
    return render(request, 'blog/blog_form.html')


@login_required
def blog_update(request, pk):
    blog = get_object_or_404(Blog, pk=pk, author=request.user)

    if request.method == 'POST':
        blog.title = request.POST['title']
        blog.content = request.POST['content']
        if 'image' in request.FILES:
            blog.image = request.FILES['image']
        blog.save()
        return redirect('blog_detail', pk=pk)

    return render(request, 'blog/blog_form.html', {'blog': blog})


@login_required
def blog_delete(request, pk):
    blog = get_object_or_404(Blog, pk=pk, author=request.user)
    blog.delete()
    return redirect('blog_list')
