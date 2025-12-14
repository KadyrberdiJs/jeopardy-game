from django.db import models

class Level(models.Model):
    name = models.CharField(max_length=50, unique=True)
    order = models.PositiveIntegerField(default=0)  # For sorting in sidebar

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    level = models.ForeignKey(Level, related_name='categories', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.level.name} - {self.name}"

class Question(models.Model):
    category = models.ForeignKey(Category, related_name='questions', on_delete=models.CASCADE)
    points = models.IntegerField(choices=[(100, 100), (200, 200), (300, 300), (400, 400), (500, 500)])  # Jeopardy-style points
    question_text = models.TextField()  # e.g., "What is the synonym for 'happy'?"
    answer = models.TextField()  # e.g., "joyful"
    is_used = models.BooleanField(default=False)  # Mark as used in a game session

    class Meta:
        unique_together = ('category', 'points')  # One question per point level per category

    def __str__(self):
        return f"{self.category.name} - {self.points}pts: {self.question_text[:50]}..."