from django.shortcuts import render
from .forms import FeedbackForm
from .models import Feedback
from django.shortcuts import redirect


def home(request):
    return render(request, 'myapp/home.html')

def about(request):
    return render(request, 'myapp/about.html')

def contact(request):
    return render(request, 'myapp/contact.html')

def feedback_form(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('feedback_list')
    else:
        form = FeedbackForm()
    return render(request, 'myapp/feedback_form.html', {'form': form})

def feedback_list(request):
    feedbacks = Feedback.objects.all().order_by('-submitted_at')
    return render(request, 'myapp/feedback_list.html', {'feedbacks': feedbacks})