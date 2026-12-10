from django.shortcuts import render, redirect, get_object_or_404
from .models import Complaint
from .forms import ComplaintForm,RegisterForm
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required

# Register Page
def register(request):
    if request.user.is_authenticated:
        return redirect('compliant_list')
    if request.method=='POST':
        form= RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form=RegisterForm()

    return render(request, 'register.html', {'form':form})

#login Page
def login_view(request):
    if request.user.is_authenticated:
        return redirect('complaint_list')
    if request.method =='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('complaint_list')
        else:
            return render(request, 'login.html', {'error': 'Invalid Username or password'})
    return render(request, 'login.html')

#logout 
@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


# CREATE OPERATION
@login_required
def add_complaint(request):
    if request.method == "POST":
        form = ComplaintForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('complaint_list')
    else:
        form = ComplaintForm()

    return render(request, 'add.html', {'form': form})


# READ OPERATION
@login_required
def complaint_list(request):
    complaints = Complaint.objects.all().order_by('-created_at')

    return render(
        request,
        'list.html',
        {'complaints': complaints}
    )


# UPDATE OPERATION
@login_required
def update_complaint(request, id):
    complaint = get_object_or_404(Complaint, id=id)

    if request.method == "POST":
        form = ComplaintForm(request.POST, instance=complaint)

        if form.is_valid():
            form.save()
            return redirect('complaint_list')
    else:
        form = ComplaintForm(instance=complaint)

    return render(request, 'update.html', {'form': form})


# DELETE OPERATION
@login_required
def delete_complaint(request, id):
    complaint = get_object_or_404(Complaint, id=id)
    complaint.delete()

    return redirect('complaint_list')