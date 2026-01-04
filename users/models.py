from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.files.storage import default_storage


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.user.username

    @property
    def avatar_url(self):
        if self.avatar and self.avatar.name:
            if default_storage.exists(self.avatar.name):
                return self.avatar.url
        return '/static/avatars/default-avatar.jpg'


# ✅ SINGLE, SAFE SIGNAL
@receiver(post_save, sender=User)
def ensure_profile_exists(sender, instance, **kwargs):
    Profile.objects.get_or_create(user=instance)
