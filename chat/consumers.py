import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth.models import User
from .models import Room, Message, UserProfile
from django.utils import timezone


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_slug = self.scope['url_route']['kwargs']['room_slug']
        self.room_group_name = f'chat_{self.room_slug}'
        self.user = self.scope['user']

        # Rejoindre le groupe de la room
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

        # Marquer l'utilisateur comme en ligne
        if self.user.is_authenticated:
            await self.set_user_online(True)

        # Envoyer la notification de connexion
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'user_status',
                'user': self.user.username,
                'status': 'online'
            }
        )

    async def disconnect(self, close_code):
        # Marquer l'utilisateur comme hors ligne
        if self.user.is_authenticated:
            await self.set_user_online(False)

        # Envoyer la notification de déconnexion
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'user_status',
                'user': self.user.username,
                'status': 'offline'
            }
        )

        # Quitter le groupe de la room
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        data = json.loads(text_data)
        message_type = data.get('type', 'chat_message')

        if message_type == 'chat_message':
            await self.handle_chat_message(data)
        elif message_type == 'typing':
            await self.handle_typing(data)
        elif message_type == 'call_signal':
            await self.handle_call_signal(data)

    async def handle_chat_message(self, data):
        message_content = data['message']
        username = data['username']
        msg_type = data.get('msg_type', 'text')
        file_url = data.get('file_url', None)

        # Sauvegarder le message en base de données
        message = await self.save_message(
            username,
            message_content,
            msg_type,
            file_url
        )

        # Envoyer le message au groupe
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message_content,
                'username': username,
                'msg_type': msg_type,
                'file_url': file_url,
                'timestamp': message['timestamp'],
                'message_id': message['id']
            }
        )

    async def handle_typing(self, data):
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'typing_indicator',
                'username': data['username'],
                'is_typing': data['is_typing']
            }
        )

    async def handle_call_signal(self, data):
        """Gérer les signaux WebRTC pour les appels"""
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'call_signal',
                'signal': data['signal'],
                'caller': data['caller'],
                'call_type': data.get('call_type', 'video')
            }
        )

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            'type': 'chat_message',
            'message': event['message'],
            'username': event['username'],
            'msg_type': event['msg_type'],
            'file_url': event.get('file_url'),
            'timestamp': event['timestamp'],
            'message_id': event['message_id']
        }))

    async def typing_indicator(self, event):
        await self.send(text_data=json.dumps({
            'type': 'typing',
            'username': event['username'],
            'is_typing': event['is_typing']
        }))

    async def user_status(self, event):
        await self.send(text_data=json.dumps({
            'type': 'user_status',
            'user': event['user'],
            'status': event['status']
        }))

    async def call_signal(self, event):
        await self.send(text_data=json.dumps({
            'type': 'call_signal',
            'signal': event['signal'],
            'caller': event['caller'],
            'call_type': event['call_type']
        }))

    @database_sync_to_async
    def save_message(self, username, message_content, msg_type, file_url):
        user = User.objects.get(username=username)
        room = Room.objects.get(slug=self.room_slug)
        
        message = Message.objects.create(
            room=room,
            user=user,
            content=message_content,
            message_type=msg_type,
        )
        
        return {
            'id': message.id,
            'timestamp': message.timestamp.strftime('%Y-%m-%d %H:%M:%S')
        }

    @database_sync_to_async
    def set_user_online(self, is_online):
        profile, created = UserProfile.objects.get_or_create(user=self.user)
        profile.is_online = is_online
        if not is_online:
            profile.last_seen = timezone.now()
        profile.save()
