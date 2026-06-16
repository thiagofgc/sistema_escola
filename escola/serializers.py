from rest_framework import serializers
from .models import Curso, Aluno

# Mudamos de ModelSerializer para HyperlinkedModelSerializer
class CursoSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Curso
        fields = ['url', 'id', 'nome', 'carga_horaria', 'descricao']

class AlunoSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Aluno
        fields = ['url', 'id', 'nome', 'matricula', 'email', 'curso']