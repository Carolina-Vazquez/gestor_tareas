from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import TaskList, Task


# GET y POST /lists/
@csrf_exempt
def task_lists(request):
    if request.method == 'GET':
        lists = TaskList.objects.all().values()
        return JsonResponse(list(lists), safe=False)

    elif request.method == 'POST':
        data = json.loads(request.body)
        new_list = TaskList.objects.create(name=data['name'])
        return JsonResponse({'id': new_list.id, 'name': new_list.name}, status=201)


# DELETE /lists/<id>/
@csrf_exempt
def delete_list(request, list_id):
    if request.method == 'DELETE':
        try:
            task_list = TaskList.objects.get(id=list_id)
            task_list.delete()
            return JsonResponse({}, status=204)
        except TaskList.DoesNotExist:
            return JsonResponse({'error': 'List not found'}, status=404)


# GET y POST /lists/<id>/tasks/
@csrf_exempt
def tasks_in_list(request, list_id):
    if request.method == 'GET':
        tasks = Task.objects.filter(task_list_id=list_id).values()
        return JsonResponse(list(tasks), safe=False)

    elif request.method == 'POST':
        data = json.loads(request.body)
        new_task = Task.objects.create(
            title=data['title'],
            task_list_id=list_id
        )
        return JsonResponse({'id': new_task.id, 'title': new_task.title}, status=201)


# PATCH y DELETE /lists/<id>/tasks/<task_id>/
@csrf_exempt
def task_detail(request, list_id, task_id):
    try:
        task = Task.objects.get(id=task_id, task_list_id=list_id)
    except Task.DoesNotExist:
        return JsonResponse({'error': 'Task not found'}, status=404)

    if request.method == 'PATCH':
        data = json.loads(request.body)
        if 'completed' in data:
            task.completed = data['completed']
        if 'title' in data:
            task.title = data['title']
        task.save()
        return JsonResponse({'id': task.id, 'title': task.title, 'completed': task.completed})

    elif request.method == 'DELETE':
        task.delete()
        return JsonResponse({}, status=204)