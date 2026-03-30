from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def inbox(request):
    emails = request.user.received.all().order_by('-timestamp')
    return render(request, 'inbox.html', {'emails': emails})


from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Email

@login_required
def send_email(request):
    if request.method == 'POST':
        to_username = request.POST.get('to')
        subject = request.POST.get('subject')
        body = request.POST.get('body')

        try:
            receiver = User.objects.get(username=to_username)

            Email.objects.create(
                sender=request.user,
                receiver=receiver,
                subject=subject,
                body=body
            )

            return redirect('inbox')

        except User.DoesNotExist:
            return render(request, 'compose.html', {
                'error': 'User not found'
            })

    return render(request, 'compose.html')

    from django.contrib.auth.decorators import login_required

@login_required
def sent_emails(request):
    emails = request.user.sent.all().order_by('-timestamp')
    return render(request, 'sent.html', {'emails': emails})