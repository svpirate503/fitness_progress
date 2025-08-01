from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.utils import timezone
from datetime import datetime
from .models import Category, Exercises, Series, RetosCategory, Retos, RetoProgress
from .forms import CategoryForm, ExercisesForm


def home(request):
    categories = Category.objects.all()
    retos_categories = RetosCategory.objects.all()
    
    context = {
        'categories': categories,
        'retos_categories': retos_categories,
        'category_form': CategoryForm(),
        'exercise_form': ExercisesForm()
    }
    
    return render(request, 'progress/home.html', context)


@csrf_exempt
def create_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            category = form.save()
            return JsonResponse({
                'success': True,
                'category': {
                    'id': category.id,
                    'name': category.name,
                    'image_url': category.image.url if category.image else None,
                    'exercises_count': 0
                }
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    return JsonResponse({'success': False, 'error': 'Método no permitido'})


@csrf_exempt
def create_exercise(request):
    if request.method == 'POST':
        form = ExercisesForm(request.POST)
        if form.is_valid():
            exercise = form.save()
            return JsonResponse({
                'success': True,
                'exercise': {
                    'id': exercise.id,
                    'name': exercise.name,
                    'category': exercise.category.name
                }
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    return JsonResponse({'success': False, 'error': 'Método no permitido'})


def get_category_exercises(request, category_id):
    """Obtiene los ejercicios de una categoría específica"""
    try:
        category = get_object_or_404(Category, id=category_id)
        exercises = Exercises.objects.filter(category=category)
        
        exercises_data = []
        for exercise in exercises:
            # Obtener la última serie del ejercicio
            last_series = Series.objects.filter(exercise=exercise).order_by('-created_at').first()
            
            exercises_data.append({
                'id': exercise.id,
                'name': exercise.name,
                'category': exercise.category.name,
                'last_series': {
                    'set': last_series.set if last_series else 0,
                    'rep': last_series.rep if last_series else 0,
                    'date': last_series.created_at.strftime('%d/%m/%Y') if last_series else None
                } if last_series else None
            })
        
        return JsonResponse({
            'success': True,
            'category': {
                'id': category.id,
                'name': category.name,
                'image_url': category.image.url if category.image else None
            },
            'exercises': exercises_data,
            'count': exercises.count()
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })


@csrf_exempt
def edit_exercise(request, exercise_id):
    """Edita un ejercicio existente"""
    try:
        exercise = get_object_or_404(Exercises, id=exercise_id)
        
        if request.method == 'POST':
            form = ExercisesForm(request.POST, instance=exercise)
            if form.is_valid():
                exercise = form.save()
                return JsonResponse({
                    'success': True,
                    'exercise': {
                        'id': exercise.id,
                        'name': exercise.name,
                        'category': exercise.category.name
                    }
                })
            else:
                return JsonResponse({
                    'success': False,
                    'errors': form.errors
                })
        
        # GET request - devolver datos del ejercicio
        return JsonResponse({
            'success': True,
            'exercise': {
                'id': exercise.id,
                'name': exercise.name,
                'category_id': exercise.category.id,
                'category_name': exercise.category.name
            }
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })


@csrf_exempt
def create_series(request, exercise_id):
    """Crea una nueva serie para un ejercicio"""
    try:
        exercise = get_object_or_404(Exercises, id=exercise_id)
        
        if request.method == 'POST':
            set_count = request.POST.get('set')
            rep_count = request.POST.get('rep')
            
            if not set_count or not rep_count:
                return JsonResponse({
                    'success': False,
                    'error': 'Set y rep son requeridos'
                })
            
            try:
                set_count = int(set_count)
                rep_count = int(rep_count)
            except ValueError:
                return JsonResponse({
                    'success': False,
                    'error': 'Set y rep deben ser números'
                })
            
            series = Series.objects.create(
                exercise=exercise,
                set=set_count,
                rep=rep_count
            )
            
            return JsonResponse({
                'success': True,
                'series': {
                    'id': series.id,
                    'set': series.set,
                    'rep': series.rep,
                    'created_at': series.created_at.strftime('%d/%m/%Y %H:%M')
                }
            })
        
        return JsonResponse({'success': False, 'error': 'Método no permitido'})
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })


def get_exercise_series(request, exercise_id):
    """Obtiene las series de un ejercicio"""
    try:
        exercise = get_object_or_404(Exercises, id=exercise_id)
        series_list = Series.objects.filter(exercise=exercise).order_by('-created_at')
        
        series_data = []
        for series in series_list:
            series_data.append({
                'id': series.id,
                'set': series.set,
                'rep': series.rep,
                'created_at': series.created_at.strftime('%d/%m/%Y %H:%M')
            })
        
        return JsonResponse({
            'success': True,
            'exercise': {
                'id': exercise.id,
                'name': exercise.name,
                'category': exercise.category.name
            },
            'series': series_data,
            'count': series_list.count()
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })


def get_all_exercises(request):
    """Obtiene todos los ejercicios para crear retos"""
    try:
        exercises = Exercises.objects.all().order_by('category__name', 'name')
        
        exercises_data = []
        for exercise in exercises:
            exercises_data.append({
                'id': exercise.id,
                'name': exercise.name,
                'category': exercise.category.name
            })
        
        return JsonResponse({
            'success': True,
            'exercises': exercises_data
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })


@csrf_exempt
def create_reto(request):
    """Crea un nuevo reto"""
    try:
        if request.method == 'POST':
            name = request.POST.get('name')
            description = request.POST.get('description')
            goal_reps = request.POST.get('goal_reps')
            category_id = request.POST.get('category')
            
            if not all([name, description, goal_reps, category_id]):
                return JsonResponse({
                    'success': False,
                    'error': 'Todos los campos son requeridos'
                })
            
            try:
                goal_reps = int(goal_reps)
                category = RetosCategory.objects.get(id=category_id)
            except (ValueError, RetosCategory.DoesNotExist):
                return JsonResponse({
                    'success': False,
                    'error': 'Datos inválidos'
                })
            
            reto = Retos.objects.create(
                name=name,
                description=description,
                goal_reps=goal_reps,
                category=category
            )
            
            return JsonResponse({
                'success': True,
                'reto': {
                    'id': reto.id,
                    'name': reto.name,
                    'description': reto.description,
                    'goal_reps': reto.goal_reps,
                    'category': reto.category.name,
                    'created_at': reto.created_at.strftime('%d/%m/%Y')
                }
            })
        
        return JsonResponse({'success': False, 'error': 'Método no permitido'})
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })


def get_retos(request):
    """Obtiene todos los retos con su progreso"""
    try:
        retos = Retos.objects.all().order_by('-created_at')
        
        retos_data = []
        for reto in retos:
            retos_data.append({
                'id': reto.id,
                'name': reto.name,
                'description': reto.description,
                'goal_reps': reto.goal_reps,
                'category': reto.category.name,
                'created_at': reto.created_at.strftime('%d/%m/%Y'),
                'progress': reto.total_progress,
                'completed': reto.is_completed,
                'progress_percentage': reto.progress_percentage
            })
        
        return JsonResponse({
            'success': True,
            'retos': retos_data
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })


@csrf_exempt
def add_reto_progress(request, reto_id):
    """Agrega progreso a un reto"""
    try:
        reto = get_object_or_404(Retos, id=reto_id)
        
        if request.method == 'POST':
            reps = request.POST.get('reps')
            
            if not reps:
                return JsonResponse({
                    'success': False,
                    'error': 'El número de reps es requerido'
                })
            
            try:
                reps = int(reps)
                if reps <= 0:
                    return JsonResponse({
                        'success': False,
                        'error': 'El número de reps debe ser mayor a 0'
                    })
            except ValueError:
                return JsonResponse({
                    'success': False,
                    'error': 'El número de reps debe ser un número válido'
                })
            
            # Crear el progreso
            progress = RetoProgress.objects.create(
                reto=reto,
                reps=reps
            )
            
            # Calcular nuevo progreso total
            new_total = reto.total_progress
            is_completed = new_total >= reto.goal_reps
            
            return JsonResponse({
                'success': True,
                'progress': {
                    'id': progress.id,
                    'reps': progress.reps,
                    'created_at': progress.created_at.strftime('%d/%m/%Y %H:%M'),
                    'total_progress': new_total,
                    'goal_reps': reto.goal_reps,
                    'is_completed': is_completed,
                    'progress_percentage': reto.progress_percentage
                }
            })
        
        return JsonResponse({'success': False, 'error': 'Método no permitido'})
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })


def get_reto_progress(request, reto_id):
    """Obtiene el historial de progreso de un reto"""
    try:
        reto = get_object_or_404(Retos, id=reto_id)
        progress_list = RetoProgress.objects.filter(reto=reto).order_by('-created_at')
        
        progress_data = []
        for progress in progress_list:
            progress_data.append({
                'id': progress.id,
                'reps': progress.reps,
                'created_at': progress.created_at.strftime('%d/%m/%Y %H:%M')
            })
        
        return JsonResponse({
            'success': True,
            'reto': {
                'id': reto.id,
                'name': reto.name,
                'description': reto.description,
                'goal_reps': reto.goal_reps,
                'total_progress': reto.total_progress,
                'is_completed': reto.is_completed,
                'progress_percentage': reto.progress_percentage
            },
            'progress': progress_data,
            'count': progress_list.count()
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })