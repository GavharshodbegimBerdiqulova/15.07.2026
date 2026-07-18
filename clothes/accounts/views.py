from django.shortcuts import render, redirect, get_object_or_404
from django.views import View

from .models import User
from .forms import UserForm


class UserListView(View):
    def get(self, request):
        users = User.objects.all().order_by("-id")
        return render(request, "list_user.html", {"users": users})


class UserCreateView(View):
    def get(self, request):
        form = UserForm()
        return render(request, "create_user.html", {"form": form})

    def post(self, request):
        form = UserForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("list-user")

        print(form.errors)
        

        return render(request, "create_user.html", {"form": form})


class UserDetailView(View):
    def get(self, request, id):
        user = get_object_or_404(User, id=id)
        return render(request, "detail_user.html", {"user": user})


class UserUpdateView(View):
    def get(self, request, id):
        user = get_object_or_404(User, id=id)
        form = UserForm(instance=user)
        return render(request, "update_user.html", {"form": form})

    def post(self, request, id):
        user = get_object_or_404(User, id=id)
        form = UserForm(request.POST, request.FILES, instance=user)

        if form.is_valid():
            form.save()
            return redirect("list-user")

        return render(request, "update_user.html", {"form": form})


class UserDeleteView(View):
    def get(self, request, id):
        user = get_object_or_404(User, id=id)
        return render(request, "delete_user.html", {"user": user})

    def post(self, request, id):
        user = get_object_or_404(User, id=id)
        user.delete()
        return redirect("list-user")


