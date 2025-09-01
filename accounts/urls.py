from django.urls import path
from .views import AccountListCreateAPIView, AccountDetailAPIView

app_name = 'accounts'

urlpatterns = [
    path('', AccountListCreateAPIView.as_view(), name='account-list-create'),
    path('<int:pk>/', AccountDetailAPIView.as_view(), name='account-detail'),
]
