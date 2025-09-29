from .models import UserProfile
from .forms import UserProfileForm, CustomUserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash

@login_required
def edit_profile(request):
	user = request.user
	profile, created = UserProfile.objects.get_or_create(user=user)
	if request.method == 'POST':
		user_form = CustomUserCreationForm(request.POST, instance=user)
		profile_form = UserProfileForm(request.POST, instance=profile)
		if user_form.is_valid() and profile_form.is_valid():
			user_form.save()
			profile_form.save()
			return redirect('profile')
	else:
		user_form = CustomUserCreationForm(instance=user)
		profile_form = UserProfileForm(instance=profile)
	return render(request, 'accounts/edit_profile.html', {'user_form': user_form, 'profile_form': profile_form})

@login_required
def change_password(request):
	if request.method == 'POST':
		form = PasswordChangeForm(request.user, request.POST)
		if form.is_valid():
			user = form.save()
			update_session_auth_hash(request, user)
			return redirect('profile')
	else:
		form = PasswordChangeForm(request.user)
	return render(request, 'accounts/change_password.html', {'form': form})
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import CustomUserCreationForm

def login_view(request):
	if request.method == 'POST':
		form = AuthenticationForm(request, data=request.POST)
		if form.is_valid():
			user = form.get_user()
			login(request, user)
			return redirect('home')
	else:
		form = AuthenticationForm()
	return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
	logout(request)
	return redirect('login')

def register(request):
	if request.method == 'POST':
		form = CustomUserCreationForm(request.POST)
		if form.is_valid():
			user = form.save(commit=False)
			user.email = form.cleaned_data['email']
			user.first_name = form.cleaned_data['first_name']
			user.last_name = form.cleaned_data['last_name']
			user.save()
			# Save extra fields to user profile if you have a profile model, or extend User model if needed
			# For now, store in session for demonstration
			request.session['phone'] = form.cleaned_data.get('phone')
			request.session['birth_date'] = str(form.cleaned_data.get('birth_date'))
			request.session['address'] = form.cleaned_data.get('address')
			request.session['gender'] = form.cleaned_data.get('gender')
			return redirect('login')
	else:
		form = CustomUserCreationForm()
	return render(request, 'accounts/register.html', {'form': form})
from django.shortcuts import render

# Create your views here.
