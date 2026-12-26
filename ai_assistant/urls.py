from django.urls import path
from . import views

app_name = 'ai_assistant'

urlpatterns = [
    path('', views.chat_page, name='chat_page'),
    path('ask/', views.ask_ai, name='ask_ai'),
]