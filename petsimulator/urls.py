from django.urls import path
from . import views

app_name = 'petsimulator'  # optional but good practice

urlpatterns = [
    path('', views.home, name='home'),
    path('game/', views.game_view, name='game'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('logout/', views.logout_view, name='logout'),
    
    # API for Phaser to send score when game ends
    path('api/submit-score/', views.submit_score, name='submit_score'),
]