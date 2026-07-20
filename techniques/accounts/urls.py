from django.urls import path

from .views import (
    UserListView,
    UserCreateView,
    UserDetailView,
    UserUpdateView,
    UserDeleteView,
)

urlpatterns = [
    path("list-user/", UserListView.as_view(), name="list-user"),
    path("create-user/", UserCreateView.as_view(), name="create-user"),
    path("detail-user/<int:pk>/", UserDetailView.as_view(), name="detail-user"),
    path("update-user/<int:pk>/", UserUpdateView.as_view(), name="update-user"),
    path("delete-user/<int:pk>/", UserDeleteView.as_view(), name="delete-user"),
]


