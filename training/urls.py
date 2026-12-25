from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("inscription/", views.signup, name="signup"),
    path("commencer/", views.start, name="start"),
    path("entrainement/<slug:kind>/", views.drill, name="drill"),
    path("test/<int:pk>/abandonner/", views.abandon, name="abandon"),
    path("test/<int:pk>/", views.take, name="take"),
    path("test/<int:pk>/sauver/", views.save, name="save"),
    path("test/<int:pk>/terminer/", views.submit, name="submit"),
    path("test/<int:pk>/resultat/", views.result, name="result"),
    path("test/<int:pk>/oral/<slug:item>/", views.record, name="record"),
    path("test/<int:pk>/oral/<slug:item>/ecouter/", views.recording, name="recording"),
]
