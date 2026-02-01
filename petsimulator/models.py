from django.db import models
from django.contrib.auth.models import User


from django.db import models
from django.contrib.auth.models import User

class PlayerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    chosen_gender = models.CharField(max_length=10, choices=[('male', 'Male'), ('female', 'Female')], default='male')
    total_games = models.PositiveIntegerField(default=0)
    total_kills = models.PositiveIntegerField(default=0)
    best_time = models.PositiveIntegerField(default=0)   # in seconds
    best_score = models.PositiveIntegerField(default=0)  # kills + time bonus

    def __str__(self):
        return f"{self.user.username}'s Profile"


class GameRun(models.Model):
    player = models.ForeignKey(User, on_delete=models.CASCADE, related_name='game_runs')
    started_at = models.DateTimeField(auto_now_add=True)
    duration_seconds = models.PositiveIntegerField(default=0)   # how long survived
    kills = models.PositiveIntegerField(default=0)
    score = models.PositiveIntegerField(default=0)             # e.g. kills * 10 + duration_seconds
    survived = models.BooleanField(default=False)              # True if timer reached 0 without dying
    died_to_mob_type = models.CharField(max_length=50, blank=True, null=True)  # optional: "zombie", "slime", etc.

    class Meta:
        ordering = ['-score']  # newest/best first

    def __str__(self):
        return f"{self.player.username} - {self.score} pts ({self.duration_seconds}s)"
    

class MobType(models.Model):
    name = models.CharField(max_length=50, unique=True)     # "Zombie", "Slime", "Goblin"
    health = models.PositiveIntegerField(default=20)
    damage = models.PositiveIntegerField(default=5)
    speed = models.FloatField(default=1.0)                  # relative to player
    spawn_weight = models.PositiveIntegerField(default=10)  # higher = more common
    sprite_key = models.CharField(max_length=100, blank=True)  # e.g. "zombie_walk" for Phaser

    def __str__(self):
        return self.name


class HighScore(models.Model):
    player = models.ForeignKey(User, on_delete=models.CASCADE)
    score = models.PositiveIntegerField()
    duration = models.PositiveIntegerField()
    kills = models.PositiveIntegerField()
    achieved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-score']