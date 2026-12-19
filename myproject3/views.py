
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from django.core.exceptions import PermissionDenied
from functools import wraps


def staff_required(view_func):

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not request.user.is_authenticated:
            return redirect("login")

        if not request.user.is_staff:
            raise PermissionDenied

        return view_func(request, *args, **kwargs)

    return wrapper


# =====================================
# 1. LOGIN - AUTHENTICATION
# =====================================

def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)
            return redirect("home")

        else:
            messages.error(request, "Invalid username or password!")

    return render(request, "login.html")


# =====================================
# 2. CREATE - REGISTER USER
# =====================================

def register_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:

            messages.error(request, "Passwords do not match!")
            return redirect("register")

        if User.objects.filter(username=username).exists():

            messages.error(request, "Username already exists!")
            return redirect("register")

        if User.objects.filter(email=email).exists():

            messages.error(request, "Email already exists!")
            return redirect("register")

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully!")

        return redirect("login")

    return render(request, "register.html")


# =====================================
# 3. READ - DISPLAY ALL USERS
# =====================================

# =====================================
# 3. READ - DISPLAY ALL USERS WITH SEARCH & PAGINATION
# =====================================

@staff_required
def user_list(request):

    search_query = request.GET.get("search", "")

    users = User.objects.all().order_by("-id")

    # Search functionality
    if search_query:
        users = users.filter(
            Q(username__icontains=search_query) |
            Q(email__icontains=search_query)
        )

    # Pagination
    paginator = Paginator(users, 5)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    return render(request, "user_list.html", {
        "users": page_obj,
        "page_obj": page_obj,
        "search_query": search_query,
        "total_users": paginator.count
    })



# =====================================
# 4. UPDATE - EDIT USER
# =====================================

@staff_required
def update_user(request, id):

    user = get_object_or_404(User, id=id)

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")

        if User.objects.filter(username=username).exclude(id=id).exists():

            messages.error(request, "Username already exists!")
            return redirect("update_user", id=id)

        if User.objects.filter(email=email).exclude(id=id).exists():

            messages.error(request, "Email already exists!")
            return redirect("update_user", id=id)

        user.username = username
        user.email = email

        user.save()

        messages.success(request, "User updated successfully!")

        return redirect("user_list")

    return render(request, "update_user.html", {"user": user})


# =====================================
# 5. DELETE - DELETE USER
# =====================================

@staff_required
def delete_user(request, id):

    user = get_object_or_404(User, id=id)

    # Only allow POST requests to delete
    if request.method == "POST":

        # Prevent deleting your own account
        if user == request.user:

            messages.error(
                request,
                "You cannot delete your own account!"
            )

            return redirect("user_list")

        username = user.username

        user.delete()

        messages.success(
            request,
            f"User '{username}' deleted successfully!"
        )

        return redirect("user_list")

    # Display confirmation page for GET requests
    return render(
        request,
        "delete_user.html",
        {"user": user}
    )


# =====================================
# 6. HOME - DASHBOARD
# =====================================

@login_required
def home(request):

    return render(request, "home.html")


# =====================================
# 7. LOGOUT
# =====================================

@login_required
def logout_view(request):

    if request.method == "POST":

        logout(request)
        return redirect("login")

    return redirect("home")
