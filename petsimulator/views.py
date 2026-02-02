from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.http import JsonResponse
from django.views.decorators.http import require_POST

# Home / Landing page
def home(request):
    context = {
        'title': 'Slime Arena RPG',
        'user': request.user if request.user.is_authenticated else None,
    }
    return render(request, 'home.html', context)

# Game page (the Phaser arena)
@login_required  # optional: require login to play (remove if public)
def game_view(request):
    context = {
        'title': 'Arena Battle',
        'player_name': request.user.username,
    }
    return render(request, 'game.html', context)

# Leaderboard (placeholder - later fetch from GameRun model)
def leaderboard(request):
    # Example: get top 10 runs (uncomment when you have GameRun model data)
    # top_runs = GameRun.objects.order_by('-score')[:10]
    context = {
        'title': 'Leaderboard',
        # 'runs': top_runs,
    }
    return render(request, 'leaderboard.html', context)

# Simple logout view
def logout_view(request):
    logout(request)
    return redirect('home')

# API endpoint example: Submit final game score (called from Phaser when game ends)
@require_POST
@login_required
def submit_score(request):
    try:
        score = int(request.POST.get('score', 0))
        kills = int(request.POST.get('kills', 0))
        duration = int(request.POST.get('duration', 0))
        survived = request.POST.get('survived', 'false') == 'true'

        # Later: save to GameRun model
        # run = GameRun.objects.create(
        #     player=request.user,
        #     score=score,
        #     kills=kills,
        #     duration_seconds=duration,
        #     survived=survived,
        # )

        return JsonResponse({
            'status': 'success',
            'message': f'Score submitted: {score} points!',
            'new_high_score': score > 1000  # dummy check
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=400)