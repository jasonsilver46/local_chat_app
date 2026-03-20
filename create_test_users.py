#!/usr/bin/env python
"""
Script pour créer des utilisateurs de test
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chat_system.settings')
django.setup()

from django.contrib.auth.models import User
from chat.models import UserProfile

def create_test_users():
    users_data = [
        {'username': 'alice', 'password': 'alice123', 'email': 'alice@test.com'},
        {'username': 'bob', 'password': 'bob123', 'email': 'bob@test.com'},
        {'username': 'charlie', 'password': 'charlie123', 'email': 'charlie@test.com'},
    ]
    
    print("Création des utilisateurs de test...\n")
    
    for user_data in users_data:
        username = user_data['username']
        
        if User.objects.filter(username=username).exists():
            print(f"❌ L'utilisateur '{username}' existe déjà")
            continue
        
        user = User.objects.create_user(
            username=username,
            email=user_data['email'],
            password=user_data['password']
        )
        
        UserProfile.objects.create(user=user, status='Disponible')
        
        print(f"✅ Utilisateur créé: {username} (mot de passe: {user_data['password']})")
    
    print("\n" + "="*60)
    print("Utilisateurs de test créés avec succès !")
    print("="*60)
    print("\nVous pouvez maintenant vous connecter avec :")
    for user_data in users_data:
        print(f"  - Username: {user_data['username']}, Password: {user_data['password']}")

if __name__ == '__main__':
    create_test_users()
