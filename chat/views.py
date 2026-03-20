from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Room, Message, UserProfile, Call
from django.utils.text import slugify
import json


def index(request):
    """Page d'accueil - redirection vers login ou chat"""
    if request.user.is_authenticated:
        return redirect('room_list')
    return redirect('login_view')


def login_view(request):
    """Page de connexion"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('room_list')
        else:
            messages.error(request, 'Identifiants incorrects')
    
    return render(request, 'chat/login.html')


def register_view(request):
    """Page d'inscription"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        
        if password != password_confirm:
            messages.error(request, 'Les mots de passe ne correspondent pas')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Ce nom d\'utilisateur existe déjà')
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            UserProfile.objects.create(user=user)
            login(request, user)
            return redirect('room_list')
    
    return render(request, 'chat/register.html')


@login_required
def logout_view(request):
    """Déconnexion"""
    logout(request)
    return redirect('login_view')


@login_required
def room_list(request):
    """Liste des salons de chat"""
    rooms = Room.objects.filter(members=request.user)
    users = User.objects.exclude(id=request.user.id)
    
    context = {
        'rooms': rooms,
        'users': users,
    }
    return render(request, 'chat/room_list.html', context)


@login_required
def room_detail(request, slug):
    """Détail d'un salon de chat"""
    room = get_object_or_404(Room, slug=slug)
    
    # Vérifier que l'utilisateur est membre
    if not room.members.filter(id=request.user.id).exists():
        messages.error(request, 'Vous n\'êtes pas membre de ce salon')
        return redirect('room_list')
    
    messages_list = room.messages.select_related('user').all()
    
    context = {
        'room': room,
        'messages': messages_list,
    }
    return render(request, 'chat/room_detail.html', context)


@login_required
@require_POST
def create_room(request):
    """Créer un nouveau salon"""
    name = request.POST.get('name')
    is_private = request.POST.get('is_private', 'false') == 'true'
    
    slug = slugify(name)
    
    # Vérifier l'unicité du slug
    counter = 1
    original_slug = slug
    while Room.objects.filter(slug=slug).exists():
        slug = f"{original_slug}-{counter}"
        counter += 1
    
    room = Room.objects.create(
        name=name,
        slug=slug,
        is_private=is_private
    )
    room.members.add(request.user)
    
    return redirect('room_detail', slug=room.slug)


@login_required
@require_POST
def create_private_chat(request):
    """Créer une conversation privée avec un utilisateur"""
    other_user_id = request.POST.get('user_id')
    other_user = get_object_or_404(User, id=other_user_id)
    
    # Vérifier si une conversation existe déjà
    existing_rooms = Room.objects.filter(
        is_private=True,
        members=request.user
    ).filter(members=other_user)
    
    if existing_rooms.exists():
        room = existing_rooms.first()
    else:
        # Créer une nouvelle conversation privée
        room_name = f"{request.user.username} & {other_user.username}"
        slug = slugify(f"private-{request.user.id}-{other_user.id}")
        
        room = Room.objects.create(
            name=room_name,
            slug=slug,
            is_private=True
        )
        room.members.add(request.user, other_user)
    
    return redirect('room_detail', slug=room.slug)


@login_required
@require_POST
def upload_file(request):
    """Upload de fichiers (images, documents, audio)"""
    if request.FILES.get('file'):
        file = request.FILES['file']
        room_slug = request.POST.get('room_slug')
        room = get_object_or_404(Room, slug=room_slug)
        
        # Déterminer le type de message
        msg_type = 'file'
        if file.content_type.startswith('image/'):
            msg_type = 'image'
        elif file.content_type.startswith('audio/'):
            msg_type = 'audio'
        elif file.content_type.startswith('video/'):
            msg_type = 'video'
        
        message = Message.objects.create(
            room=room,
            user=request.user,
            message_type=msg_type,
            file=file,
            content=file.name
        )
        
        return JsonResponse({
            'success': True,
            'file_url': message.file.url,
            'message_id': message.id,
            'msg_type': msg_type
        })
    
    return JsonResponse({'success': False, 'error': 'Aucun fichier fourni'})


@login_required
def get_messages(request, slug):
    """Récupérer les messages d'un salon (API JSON)"""
    room = get_object_or_404(Room, slug=slug)
    messages_list = room.messages.select_related('user').all()
    
    data = [{
        'id': msg.id,
        'username': msg.user.username,
        'content': msg.content,
        'message_type': msg.message_type,
        'file_url': msg.file.url if msg.file else None,
        'timestamp': msg.timestamp.strftime('%Y-%m-%d %H:%M:%S')
    } for msg in messages_list]
    
    return JsonResponse({'messages': data})
