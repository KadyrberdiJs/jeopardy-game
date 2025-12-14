from rest_framework import viewsets, generics, status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Category, Level, Question
from .serializers import CategorySerializer, LevelSerializer, QuestionSerializer, BoardSerializer, AnswerSubmissionSerializer
from django.views.generic import TemplateView

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class QuestionViewSet(viewsets.ModelViewSet):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer

from django.shortcuts import get_object_or_404

class LevelListView(generics.ListAPIView):
    queryset = Level.objects.all()
    serializer_class = LevelSerializer  # We'll create a simple one

class GameBoardView(generics.ListAPIView):
    serializer_class = BoardSerializer

    def get_queryset(self):
        level_id = self.kwargs.get('level_id')
        if level_id:
            level = get_object_or_404(Level, id=level_id)
            return level.categories.all()[:5]  # 5 categories per board
        return Category.objects.all()[:5]  # fallback


class RevealQuestionView(generics.RetrieveUpdateAPIView):
    # Reveal question details and mark as used
    serializer_class = QuestionSerializer
    queryset = Question.objects.all()

    def retrieve(self, request, *args, **kwargs):
        question = self.get_object()
        if question.is_used:
            return Response({"error": "Question already used"}, status=status.HTTP_400_BAD_REQUEST)
        question.is_used = True
        question.save()
        serializer = self.get_serializer(question)
        data = serializer.data
        data.pop('answer', None)  # Hide answer until submission
        return Response(data)

class SubmitAnswerView(generics.GenericAPIView):
    serializer_class = AnswerSubmissionSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        question_id = serializer.validated_data['question_id']
        user_answer = serializer.validated_data['user_answer'].strip().lower()

        question = get_object_or_404(Question, id=question_id)

        # Normalize stored answer: lowercase and strip
        correct_answer_normalized = question.answer.strip().lower()

        # Check if user answer matches exactly or contains the correct one (flexible for minor variations)
        is_correct = (
            user_answer == correct_answer_normalized or
            correct_answer_normalized in user_answer or  # e.g., user types "a pizza"
            user_answer in correct_answer_normalized     # e.g., user types just "pizza" when answer is "pizza pie"
        )

        if is_correct:
            points_earned = question.points
        else:
            points_earned = 0

        response_data = {
            "is_correct": is_correct,
            "points": points_earned,
            # Always send the original answer for feedback (never None/N/A)
            "correct_answer": question.answer.strip(),  
        }

        return Response(response_data)

class ResetGameView(generics.GenericAPIView):
    def post(self, request):
        Question.objects.update(is_used=False)
        return Response({"message": "All questions reset"})

class GameFrontendView(TemplateView):
    template_name = 'index.html'