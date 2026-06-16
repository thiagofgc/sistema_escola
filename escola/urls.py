from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CursoViewSet, AlunoViewSet  # Verifique as maiúsculas aqui!

router = DefaultRouter()
router.register(r'cursos', CursoViewSet)
router.register(r'alunos', AlunoViewSet)

urlpatterns = [
    path('', include(router.urls)),
]