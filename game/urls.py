from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, GameFrontendView, LevelListView, QuestionViewSet, GameBoardView, ResetGameView, RevealQuestionView, SubmitAnswerView

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'questions', QuestionViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('levels/', LevelListView.as_view(), name='level-list'),
    path('board/', GameBoardView.as_view(), name='game-board'),  # default
    path('board/<int:level_id>/', GameBoardView.as_view(), name='game-board-level'),
    path('reveal/<int:pk>/', RevealQuestionView.as_view(), name='reveal-question'),
    path('submit-answer/', SubmitAnswerView.as_view(), name='submit-answer'),
    path('home/', GameFrontendView.as_view(), name='home'),
    path('reset/', ResetGameView.as_view(), name='reset-game'),
]