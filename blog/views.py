from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Post, Comment, Like
from .forms import PostForm, CommentForm

def post_list(request):
	posts = Post.objects.all().order_by('-created_at')
	return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, pk):
	post = get_object_or_404(Post, pk=pk)
	comments = post.comments.all().order_by('created_at')
	is_liked = False
	if request.user.is_authenticated:
		is_liked = Like.objects.filter(post=post, user=request.user).exists()
	return render(request, 'blog/post_detail.html', {'post': post, 'comments': comments, 'is_liked': is_liked})

@login_required
def post_create(request):
	if request.method == 'POST':
		form = PostForm(request.POST)
		if form.is_valid():
			post = form.save(commit=False)
			post.author = request.user
			post.save()
			return redirect('post_list')
	else:
		form = PostForm()
	return render(request, 'blog/post_form.html', {'form': form, 'action': 'Add'})

@login_required
def post_edit(request, pk):
	post = get_object_or_404(Post, pk=pk)
	if post.author != request.user:
		return HttpResponseForbidden()
	if request.method == 'POST':
		form = PostForm(request.POST, instance=post)
		if form.is_valid():
			form.save()
			return redirect('post_detail', pk=post.pk)
	else:
		form = PostForm(instance=post)
	return render(request, 'blog/post_form.html', {'form': form, 'action': 'Edit'})

@login_required
def post_delete(request, pk):
	post = get_object_or_404(Post, pk=pk)
	if post.author != request.user:
		return HttpResponseForbidden()
	if request.method == 'POST':
		post.delete()
		return redirect('post_list')
	return render(request, 'blog/post_confirm_delete.html', {'post': post})

@login_required
def add_comment(request, pk):
	post = get_object_or_404(Post, pk=pk)
	if request.method == 'POST':
		form = CommentForm(request.POST)
		if form.is_valid():
			comment = form.save(commit=False)
			comment.author = request.user
			comment.post = post
			comment.save()
			return redirect('post_detail', pk=pk)
	else:
		form = CommentForm()
	return render(request, 'blog/comment_form.html', {'form': form})

@login_required
def like_post(request, pk):
	post = get_object_or_404(Post, pk=pk)
	like, created = Like.objects.get_or_create(post=post, user=request.user)
	if not created:
		like.delete()
	return redirect('post_detail', pk=pk)
from django.shortcuts import render

# Create your views here.
