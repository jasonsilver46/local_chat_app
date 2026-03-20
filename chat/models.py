from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Room(models.Model):
    """Salon de chat pour conversations de groupe ou privées"""
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    is_private = models.BooleanField(default=False)
    members = models.ManyToManyField(User, related_name='chat_rooms')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        return self.name

    def get_last_message(self):
        return self.messages.order_by('-timestamp').first()


class Message(models.Model):
    """Messages texte, audio ou avec fichiers"""
    MESSAGE_TYPES = [
        ('text', 'Text'),
        ('image', 'Image'),
        ('file', 'File'),
        ('audio', 'Audio'),
        ('video', 'Video'),
    ]

    room = models.ForeignKey(Room, related_name='messages', on_delete=models.CASCADE)
    user = models.ForeignKey(User, related_name='messages', on_delete=models.CASCADE)
    content = models.TextField(blank=True, null=True)
    message_type = models.CharField(max_length=10, choices=MESSAGE_TYPES, default='text')
    file = models.FileField(upload_to='chat_files/%Y/%m/%d/', blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    read_by = models.ManyToManyField(User, related_name='read_messages', blank=True)

    class Meta:
        ordering = ['timestamp']

    def __str__(self):
        return f"{self.user.username}: {self.content[:50] if self.content else self.message_type}"


class UserProfile(models.Model):
    """Profil utilisateur étendu"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    status = models.CharField(max_length=255, blank=True, default='Disponible')
    is_online = models.BooleanField(default=False)
    last_seen = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Profil de {self.user.username}"


class Call(models.Model):
    """Historique des appels audio/vidéo"""
    CALL_TYPES = [
        ('audio', 'Audio'),
        ('video', 'Video'),
    ]

    CALL_STATUS = [
        ('initiated', 'Initiated'),
        ('ringing', 'Ringing'),
        ('answered', 'Answered'),
        ('ended', 'Ended'),
        ('missed', 'Missed'),
    ]

    room = models.ForeignKey(Room, related_name='calls', on_delete=models.CASCADE)
    caller = models.ForeignKey(User, related_name='initiated_calls', on_delete=models.CASCADE)
    receiver = models.ForeignKey(User, related_name='received_calls', on_delete=models.CASCADE)
    call_type = models.CharField(max_length=10, choices=CALL_TYPES)
    status = models.CharField(max_length=20, choices=CALL_STATUS, default='initiated')
    started_at = models.DateTimeField(auto_now_add=True)
    ended_at = models.DateTimeField(blank=True, null=True)
    duration = models.IntegerField(default=0, help_text='Durée en secondes')

    def __str__(self):
        return f"{self.call_type} call from {self.caller} to {self.receiver}"
