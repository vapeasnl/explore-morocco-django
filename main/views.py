from django.shortcuts import render

# Culture submenus
def culture_music(request):
	return render(request, 'main/culture_music.html')

def culture_music_detail(request, genre):
	return render(request, 'main/culture_music_detail.html', {'genre': genre})

def culture_cuisine(request):
	return render(request, 'main/culture_cuisine.html')

def culture_cuisine_detail(request, dish):
	return render(request, 'main/culture_cuisine_detail.html', {'dish': dish})

def culture_tradition(request):
	return render(request, 'main/culture_tradition.html')

def culture_tradition_detail(request, theme):
	return render(request, 'main/culture_tradition_detail.html', {'theme': theme})

def culture_clothing(request):
	return render(request, 'main/culture_clothing.html')

def culture_clothing_detail(request, item):
	return render(request, 'main/culture_clothing_detail.html', {'item': item})
from .models import GalleryPhoto
from .forms import GalleryPhotoForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import HttpResponseForbidden
def gallery(request):
	photos = GalleryPhoto.objects.all().order_by('-created_at')
	return render(request, 'main/gallery.html', {'photos': photos})

@login_required
def add_photo(request):
	if request.method == 'POST':
		form = GalleryPhotoForm(request.POST, request.FILES)
		if form.is_valid():
			photo = form.save(commit=False)
			photo.user = request.user
			photo.save()
			return redirect('gallery')
	else:
		form = GalleryPhotoForm()
	return render(request, 'main/gallery_photo_form.html', {'form': form, 'action': 'Add'})

@login_required
def edit_photo(request, photo_id):
	photo = GalleryPhoto.objects.get(id=photo_id)
	if not (request.user == photo.user or request.user.is_staff or request.user.is_superuser):
		return HttpResponseForbidden()
	if request.method == 'POST':
		form = GalleryPhotoForm(request.POST, request.FILES, instance=photo)
		if form.is_valid():
			form.save()
			return redirect('gallery')
	else:
		form = GalleryPhotoForm(instance=photo)
	return render(request, 'main/gallery_photo_form.html', {'form': form, 'action': 'Edit'})

@login_required
def delete_photo(request, photo_id):
	photo = GalleryPhoto.objects.get(id=photo_id)
	if not (request.user == photo.user or request.user.is_staff or request.user.is_superuser):
		return HttpResponseForbidden()
	if request.method == 'POST':
		photo.delete()
		return redirect('gallery')
	return render(request, 'main/gallery_photo_confirm_delete.html', {'photo': photo})
from events.models import Event
def city_detail(request, city):
	# Example city data (in a real app, use a database or API)
	cities = {
		'marrakech': {
			'name': 'Marrakech',
			'image': 'https://images.unsplash.com/photo-1464983953574-0892a716854b?auto=format&fit=crop&w=800&q=80',
			'description': 'The Red City, famous for its souks, palaces, and Jemaa el-Fnaa.',
			'culture': 'Marrakech is known for its vibrant arts, music, and traditional Moroccan crafts.',
			'monuments': ['Koutoubia Mosque', 'Bahia Palace', 'Saadian Tombs'],
			'landscapes': ['Majorelle Garden', 'Atlas Mountains'],
			'places': ['Jemaa el-Fnaa', 'Medina', 'Menara Gardens'],
		},
		'chefchaouen': {
			'name': 'Chefchaouen',
			'image': 'https://images.unsplash.com/photo-1502086223501-7ea6ecd79368?auto=format&fit=crop&w=800&q=80',
			'description': 'The Blue Pearl, famous for its blue-washed streets and mountain views.',
			'culture': 'A blend of Berber and Andalusian influences, known for weaving and handicrafts.',
			'monuments': ['Kasbah Museum', 'Grand Mosque'],
			'landscapes': ['Rif Mountains', 'Akchour Waterfalls'],
			'places': ['Medina', 'Plaza Uta el-Hammam'],
		},
		'sahara': {
			'name': 'Sahara Desert',
			'image': 'https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=800&q=80',
			'description': 'Vast golden dunes, camel trekking, and magical starry nights.',
			'culture': 'Nomadic Berber traditions, music, and desert festivals.',
			'monuments': ['Erg Chebbi Dunes'],
			'landscapes': ['Sand dunes', 'Oases'],
			'places': ['Merzouga', 'Zagora'],
		},
		'fes': {
			'name': 'Fes',
			'image': 'https://images.unsplash.com/photo-1512453979798-5ea266f8880c?auto=format&fit=crop&w=800&q=80',
			'description': 'Ancient city with the world’s oldest university and a maze-like medina.',
			'culture': 'Center of Islamic learning, tanneries, and traditional crafts.',
			'monuments': ['Al Quaraouiyine University', 'Bou Inania Madrasa'],
			'landscapes': ['Medina', 'Surrounding hills'],
			'places': ['Tanneries', 'Bab Bou Jeloud'],
		},
		'casablanca': {
			'name': 'Casablanca',
			'image': 'https://images.unsplash.com/photo-1465156799763-2c087c332922?auto=format&fit=crop&w=800&q=80',
			'description': 'Morocco’s largest city, known for the Hassan II Mosque and modern life.',
			'culture': 'Cosmopolitan, with a mix of Moroccan and European influences.',
			'monuments': ['Hassan II Mosque', 'Royal Palace'],
			'landscapes': ['Atlantic coast'],
			'places': ['Corniche', 'Old Medina'],
		},
		'essaouira': {
			'name': 'Essaouira',
			'image': 'https://images.unsplash.com/photo-1509228468518-180dd4864904?auto=format&fit=crop&w=800&q=80',
			'description': 'Coastal city with beautiful beaches and a charming medina.',
			'culture': 'Known for Gnaoua music, art, and seafood cuisine.',
			'monuments': ['Skala de la Ville', 'City Walls'],
			'landscapes': ['Beaches', 'Port'],
			'places': ['Medina', 'Moulay Hassan Square'],
		},
	}
	city_key = city.lower()
	city_data = cities.get(city_key)
	if not city_data:
		return render(request, 'main/city_not_found.html', {'city': city})
	events = Event.objects.filter(location__icontains=city_data['name'])
	return render(request, 'main/city_detail.html', {'city': city_data, 'events': events})
from django.contrib.auth.decorators import login_required
from events.models import Event
from accounts.models import UserProfile
@login_required
def profile(request):
	user_events = Event.objects.filter(created_by=request.user)
	user_photos = GalleryPhoto.objects.filter(user=request.user)
	# Get or create user profile
	profile, created = UserProfile.objects.get_or_create(user=request.user)
	return render(request, 'main/profile.html', {
		'user_events': user_events,
		'user_photos': user_photos,
		'profile': profile,
	})
from django.shortcuts import render, redirect

def home(request):
	return render(request, 'main/home.html')

def destinations(request):
	return render(request, 'main/destinations.html')

def culture(request):
	return render(request, 'main/culture.html')

def gallery(request):
	return render(request, 'main/gallery.html')

def contact(request):
	return render(request, 'main/contact.html')
from django.shortcuts import render

