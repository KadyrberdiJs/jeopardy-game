from rest_framework import serializers
from .models import Category, Level, Question

class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ['id', 'points', 'question_text', 'answer', 'is_used']  # Exclude answer initially if needed

class CategorySerializer(serializers.ModelSerializer):
    questions = QuestionSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'questions']

class BoardSerializer(serializers.ModelSerializer):
    # Simplified for board: show points available per category (hide details until selected)
    available_questions = serializers.SerializerMethodField()

    def get_available_questions(self, obj):
        return [
            {'points': q.points, 'id': q.id}
            for q in obj.questions.filter(is_used=False)
        ]

    class Meta:
        model = Category
        fields = ['id', 'name', 'available_questions']

class AnswerSubmissionSerializer(serializers.Serializer):
    question_id = serializers.IntegerField()
    user_answer = serializers.CharField(max_length=255)

    
class LevelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Level
        fields = ['id', 'name']