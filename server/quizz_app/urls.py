from rest_framework import routers
from .api import *
from django.urls import path
from django.urls import re_path
from django.views.decorators.csrf import csrf_exempt
from .views import *
router = routers.DefaultRouter() 
router.register('questions', questionViewSet, 'questions' )

urlpatterns = [
    # url(r'^questions/$', QuestionView.as_view()),
    re_path(r'^profile/$', ProfileUpdateView.as_view()),
    re_path(r'^retrait/$', RetraitView.as_view()),
    re_path(r'^wallet/$', WalletView.as_view()),
]

urlpatterns += router.urls

