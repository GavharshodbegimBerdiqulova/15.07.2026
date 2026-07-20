from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.urls import reverse_lazy
from .models import User
from .forms import UserForm
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView, DetailView


class HomePageView(TemplateView):
    template_name = 'index.html'


class UserListView(ListView):
    queryset = User.objects.all().order_by("-pk")
    template_name = "list_user.html"
    context_object_name = 'users'


# class UserListView(View):
#     def get(self, request):
#         users = User.objects.all().order_by("-id")
#         return render(request, "list_user.html", {"users": users})


class UserCreateView(CreateView):
    model = User
    form_class = UserForm
    template_name = 'create_user.html'
    success_url = reverse_lazy('list-user')


# class UserCreateView(View):
#     def get(self, request):
#         form = UserForm()
#         return render(request, "create_user.html", {"form": form})

#     def post(self, request):
#         form = UserForm(request.POST)

#         if form.is_valid():
#             form.save()
#             return redirect("list-user")

#         print(form.errors)
#         return render(request, "create_user.html", {"form": form})


class UserDetailView(DetailView):
    model = User
    template_name = 'detail_user.html'
    context_object_name = 'user'

# class UserDetailView(View):
#     def get(self, request, id):
#         user = get_object_or_404(User, id=id)
#         return render(request, "detail_user.html", {"user": user})


class UserUpdateView(View):
    model = User
    form_class = UserForm
    template_name = 'update_user.html'
    success_url = reverse_lazy('list-user')


# class UserUpdateView(View):
#     def get(self, request, id):
#         user = get_object_or_404(User, id=id)
#         form = UserForm(instance=user)
#         return render(request, "update_user.html", {"form": form})

#     def post(self, request, id):
#         user = get_object_or_404(User, id=id)
#         form = UserForm(request.POST, request.FILES, instance=user)

#         if form.is_valid():
#             form.save()
#             return redirect("list-user")

#         return render(request, "update_user.html", {"form": form})


class UserDeleteView(DeleteView):
    fields = [
        'first_name', 
        'last_name', 
        'username', 
        'email',
        'phone',
        'adress'
    ]
    model = User
    template_name = 'delete_user.html'
    context_object_name = 'user'
    success_url = reverse_lazy ('list-user')


# class UserDeleteView(View):
#     def get(self, request, id):
#         user = get_object_or_404(User, id=id)
#         return render(request, "delete_user.html", {"user": user})

#     def post(self, request, id):
#         user = get_object_or_404(User, id=id)
#         user.delete()
#         return redirect("list-user")


