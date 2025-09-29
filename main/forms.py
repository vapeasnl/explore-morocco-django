from django import forms
from .models import GalleryPhoto

class GalleryPhotoForm(forms.ModelForm):
    class Meta:
        model = GalleryPhoto
        fields = ['title', 'description', 'city', 'image']
