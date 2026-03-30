from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def inbox(request):
    emails = request.user.received.all().order_by('-timestamp')
    return render(request, 'inbox.html', {'emails': emails})