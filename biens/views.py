import json
import requests
import uuid
import os
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from .models import Bien, Category, Tag, UploadFiles
from .forms import BienModelForm, UploadFileForm

def index(request):
    biens = Bien.objects.filter(is_published=True)
    return render(request, 'biens/index.html', {'biens': biens, 'cat_selected': 0})

def show_post(request, post_slug):
    post = get_object_or_404(Bien, slug=post_slug)
    return render(request, 'biens/post.html', {'post': post})

def show_category(request, cat_slug):
    category = get_object_or_404(Category, slug=cat_slug)
    biens = Bien.objects.filter(category=category, is_published=True)
    return render(request, 'biens/index.html', {'biens': biens, 'cat_selected': category.pk})

def show_tag_postlist(request, tag_slug):
    tag = get_object_or_404(Tag, slug=tag_slug)
    biens = tag.biens.filter(is_published=True)
    return render(request, 'biens/index.html', {'biens': biens, 'cat_selected': 0})

def add_bien(request):
    if request.method == 'POST':
        form = BienModelForm(request.POST, request.FILES)
        if form.is_valid():
            bien = form.save(commit=False)
            bien.author = request.user
            bien.save()
            form.save_m2m()
            return redirect(bien.get_absolute_url())
    else:
        form = BienModelForm()
    return render(request, 'biens/add_bien.html', {'form': form})

def handle_uploaded_file(f):
    upload_dir = os.path.join(settings.BASE_DIR, 'uploads')
    if not os.path.exists(upload_dir):
        os.makedirs(upload_dir)
    name, ext = os.path.splitext(f.name)
    unique_name = f"{name}_{uuid.uuid4().hex}{ext}"
    file_path = os.path.join(upload_dir, unique_name)
    with open(file_path, 'wb+') as destination:
        for chunk in f.chunks():
            destination.write(chunk)

@csrf_exempt
def yandex_gpt_chat(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_message = data.get('message', '')
            if not user_message:
                return JsonResponse({'error': 'Message vide'}, status=400)

            url = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"
            headers = {
                "Authorization": f"Api-Key {settings.YANDEX_API_KEY}",
                "Content-Type": "application/json"
            }
            payload = {
                "modelUri": f"gpt://{settings.YANDEX_FOLDER_ID}/yandexgpt-lite/latest",
                "completionOptions": {
                    "stream": False,
                    "temperature": 0.7,
                    "maxTokens": 2000
                },
                "messages": [
                    {
                        "role": "system",
                        "text": "Tu es un assistant spécialisé dans l'immobilier. Réponds de manière utile et courtoise."
                    },
                    {
                        "role": "user",
                        "text": user_message
                    }
                ]
            }
            response = requests.post(url, headers=headers, json=payload, timeout=60)

            if response.status_code == 200:
                result = response.json()
                ai_answer = result['result']['alternatives'][0]['message']['text']
                return JsonResponse({'reply': ai_answer})
            else:
                return JsonResponse({'error': f'Erreur YandexGPT: {response.status_code}'}, status=500)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'Méthode non autorisée'}, status=405)
def test_map(request):
    return render(request, 'biens/test_map.html')
def map_test(request):
    return render(request, 'biens/map_test.html')