from django.core.management.base import BaseCommand
from django.core.files import File
from django.conf import settings
import os
from progress.models import Category, Exercises, RetosCategory, Retos, RetoProgress


class Command(BaseCommand):
    help = 'Crea datos de ejemplo para el fitness tracker'

    def handle(self, *args, **options):
        # Crear categorías con imágenes de ejemplo
        categories_data = [
            {
                'name': 'Espalda',
                'image_name': 'back.jpg'
            },
            {
                'name': 'Piernas',
                'image_name': 'legs.jpg'
            },
            {
                'name': 'Pecho',
                'image_name': 'chest.jpg'
            },
            {
                'name': 'Hombros',
                'image_name': 'shoulders.jpg'
            },
            {
                'name': 'Brazos',
                'image_name': 'arms.jpg'
            },
            {
                'name': 'Abdomen',
                'image_name': 'abs.jpg'
            },
            {
                'name': 'Cardio',
                'image_name': 'cardio.jpg'
            },
            {
                'name': 'Flexibilidad',
                'image_name': 'flexibility.jpg'
            }
        ]
        
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(name=cat_data['name'])
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Categoría creada: {cat_data["name"]}')
                )
            
            # Agregar ejercicios de ejemplo para cada categoría
            if cat_data['name'] == 'Espalda':
                exercises = ['Dominadas', 'Remo con barra', 'Pulldown', 'Remo con mancuernas']
            elif cat_data['name'] == 'Piernas':
                exercises = ['Sentadillas', 'Peso muerto', 'Press de piernas', 'Extensiones']
            elif cat_data['name'] == 'Pecho':
                exercises = ['Press de banca', 'Press inclinado', 'Aperturas', 'Fondos']
            elif cat_data['name'] == 'Hombros':
                exercises = ['Press militar', 'Elevaciones laterales', 'Elevaciones frontales', 'Remo vertical']
            elif cat_data['name'] == 'Brazos':
                exercises = ['Curl de bíceps', 'Extensiones de tríceps', 'Martillo', 'Press francés']
            elif cat_data['name'] == 'Abdomen':
                exercises = ['Crunches', 'Plancha', 'Elevaciones de piernas', 'Russian twists']
            elif cat_data['name'] == 'Cardio':
                exercises = ['Correr', 'Bicicleta', 'Elíptica', 'Saltar cuerda']
            elif cat_data['name'] == 'Flexibilidad':
                exercises = ['Estiramientos', 'Yoga', 'Pilates', 'Movilidad']
            
            for exercise_name in exercises:
                exercise, created = Exercises.objects.get_or_create(
                    name=exercise_name,
                    category=category
                )
                if created:
                    self.stdout.write(
                        self.style.SUCCESS(f'  - Ejercicio creado: {exercise_name}')
                    )
        
        # Crear categorías de retos
        retos_categories_data = [
            'Fuerza',
            'Resistencia',
            'Flexibilidad',
            'Cardio',
            'General'
        ]
        
        for cat_name in retos_categories_data:
            category, created = RetosCategory.objects.get_or_create(name=cat_name)
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Categoría de retos creada: {cat_name}')
                )
        
        # Crear retos de ejemplo
        retos_data = [
            {
                'name': '100 Pull-ups en una semana',
                'description': 'Completar 100 dominadas durante la semana, distribuidas en diferentes días.',
                'goal_reps': 100,
                'category': 'Fuerza'
            },
            {
                'name': '30 días de plancha',
                'description': 'Hacer plancha todos los días durante 30 días, aumentando el tiempo progresivamente.',
                'goal_reps': 30,
                'category': 'Resistencia'
            },
            {
                'name': '50 Push-ups diarios',
                'description': 'Completar 50 flexiones de pecho todos los días durante una semana.',
                'goal_reps': 350,
                'category': 'Fuerza'
            },
            {
                'name': '10km de running',
                'description': 'Completar 10 kilómetros de carrera en una semana.',
                'goal_reps': 10,
                'category': 'Cardio'
            }
        ]
        
        for reto_data in retos_data:
            category = RetosCategory.objects.get(name=reto_data['category'])
            reto, created = Retos.objects.get_or_create(
                name=reto_data['name'],
                defaults={
                    'description': reto_data['description'],
                    'goal_reps': reto_data['goal_reps'],
                    'category': category
                }
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Reto creado: {reto_data["name"]}')
                )
        
        self.stdout.write(
            self.style.SUCCESS('¡Datos de ejemplo creados exitosamente!')
        )
        self.stdout.write(
            self.style.WARNING('Nota: Para agregar imágenes a las categorías, sube archivos manualmente desde la interfaz web.')
        ) 