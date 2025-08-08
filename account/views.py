import requests
import urllib.parse
from django.conf import settings
from django.shortcuts import redirect, render
from django.http import JsonResponse
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken

def google_login(request):
    redirect_uri = 'http://localhost:8000/account/google/callback/'
    auth_url = 'https://accounts.google.com/o/oauth2/v2/auth'

    params = {
        'client_id': settings.GOOGLE_CLIENT_ID,
        'redirect_uri': redirect_uri,
        'response_type': 'code',
        'scope': 'email profile',
        'access_type': 'offline',
        'prompt': 'consent',
    }

    google_auth_url = f"{auth_url}?{urllib.parse.urlencode(params)}"

    return render(request, 'account/google_login.html', {
        'google_auth_url': google_auth_url
    })

def google_callback(request):
    code = request.GET.get('code')

    if not code:
        return JsonResponse({'error': 'No code provided'}, status=400)

    # Step 1: Get token from Google
    token_url = 'https://oauth2.googleapis.com/token'
    token_data = {
        'code': code,
        'client_id': settings.GOOGLE_CLIENT_ID,
        'client_secret': settings.GOOGLE_CLIENT_SECRET,
        'redirect_uri': 'http://localhost:8000/account/google/callback/',
        'grant_type': 'authorization_code'
    }

    token_r = requests.post(token_url, data=token_data)
    token_json = token_r.json()
    access_token = token_json.get('access_token')

    if not access_token:
        return JsonResponse({'error': 'Token error'}, status=400)

    user_info_url = 'https://www.googleapis.com/oauth2/v1/userinfo'
    user_info_params = {'access_token': access_token}
    user_info_r = requests.get(user_info_url, params=user_info_params)
    user_info = user_info_r.json()

    email = user_info.get('email')
    username = user_info.get('name') or email.split('@')[0]
    avatar = user_info.get('picture')
    google_id = user_info.get('id')

    if not email:
        return JsonResponse({'error': 'Email not found'}, status=400)

    # Step 3: Save or get user from DB
    User = get_user_model()
    user, created = User.objects.get_or_create(email=email, defaults={
        'username': username,
        'avatar': avatar,
        'google_id': google_id
    })

    if not created:
        updated = False
        if not user.avatar and avatar:
            user.avatar = avatar
            updated = True
        if not user.google_id and google_id:
            user.google_id = google_id
            updated = True
        if updated:
            user.save()

    refresh = RefreshToken.for_user(user)
    return JsonResponse({
        'refresh': str(refresh),
        'access': str(refresh.access_token),
        'user': {
            'email': user.email,
            'username': user.username,
            'avatar': user.avatar
        }
    })


    return JsonResponse({'user': user_info})
