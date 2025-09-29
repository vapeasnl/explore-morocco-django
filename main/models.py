from django.db import models
from django.contrib.auth.models import User

class GalleryPhoto(models.Model):
	title = models.CharField(max_length=100)
	description = models.TextField()
	city = models.CharField(max_length=100, blank=True)
	image = models.ImageField(upload_to='gallery/')
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.title
from django.db import models

# Create your models here.
