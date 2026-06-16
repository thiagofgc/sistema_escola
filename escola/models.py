from django.db import models


class Curso(models.Model):
    # Campos da tabela Curso
    nome = models.CharField(max_length=100)
    carga_horaria = models.IntegerField()
    descricao = models.TextField(blank=True, null=True) # blank e null permitem que esse campo fique vazio

    # Esse método faz o Django mostrar o nome do curso (em vez de "Curso object (1)") no painel
    def __str__(self):
        return self.nome


class Aluno(models.Model):
    # Campos da tabela Aluno
    nome = models.CharField(max_length=100)
    matricula = models.CharField(max_length=20, unique=True) # unique=True impede matrículas duplicadas
    email = models.EmailField()
    
    # RELACIONAMENTO (Chave Estrangeira): Vincula o Aluno a um Curso.
    # on_delete=models.CASCADE significa que se um curso for deletado, os alunos dele também serão.
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='alunos')

    def __str__(self):
        return self.nome