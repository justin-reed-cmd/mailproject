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

from django.shortcuts import get_object_or_404

@login_required
def email_detail(request, email_id):
    email = get_object_or_404(Email, id=email_id)

    # Security check (only sender or receiver can open)
    if request.user != email.receiver and request.user != email.sender:
        # return redirect('inbox')
        return redirect('sent')

    # Mark as read (only if receiver opens it)
    if request.user == email.receiver and not email.is_read:
        email.is_read = True
        email.save()

    return render(request, 'email_detail.html', {'email': email})

from django.contrib.auth.models import User
from django.shortcuts import render, redirect

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        # Check password match
        if password != confirm:
            return render(request, 'register.html', {'error': 'Passwords do not match'})

        # Check if user exists
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})

        # Create user
        User.objects.create_user(username=username, password=password)

        return redirect('login')

    return render(request, 'register.html')