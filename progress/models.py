from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=200)
    image = models.FileField(upload_to='category_images/', null=True, blank=True)


    def __str__(self):
        return self.name


class Exercises(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)




    def __str__(self):
        return self.name


class Series(models.Model):
    exercise = models.ForeignKey(Exercises, on_delete=models.CASCADE)
    set = models.IntegerField()
    rep = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']


    def __str__(self):
        return f"Serie {self.set} de {self.exercise.name}"


class RetosCategory(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Retos(models.Model):
    category = models.ForeignKey(RetosCategory, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    goal_reps = models.IntegerField()

    def __str__(self):
        return self.name

    @property
    def total_progress(self):
        """Calcula el progreso total del reto"""
        return self.reto_progress.aggregate(total=models.Sum('reps'))['total'] or 0

    @property
    def is_completed(self):
        """Verifica si el reto está completado"""
        return self.total_progress >= self.goal_reps

    @property
    def progress_percentage(self):
        """Calcula el porcentaje de progreso"""
        if self.goal_reps == 0:
            return 0
        return min((self.total_progress / self.goal_reps) * 100, 100)


class RetoProgress(models.Model):
    reto = models.ForeignKey(Retos, on_delete=models.CASCADE, related_name='reto_progress')
    reps = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.reps} reps para {self.reto.name} - {self.created_at.strftime('%d/%m/%Y %H:%M')}"





