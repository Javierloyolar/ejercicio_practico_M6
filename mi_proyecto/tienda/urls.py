from django.urls import path
from .views import home, registro, PanelView

urlpatterns = [
    path('', home, name='home'),
    path('registro/', registro, name='registro'),
    path('panel/', PanelView.as_view(), name='panel'),
]