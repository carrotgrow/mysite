from django.shortcuts import render

def grade_calculator(request):
    return render(request, 'calculator/grade_calculator.html')