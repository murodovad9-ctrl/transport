from django.urls import path
from .views import AvtosalonListApiView, TransportListApiView, TransportCreateApiView, TransportDeleteApiView, \
    TransportEditApiView

urlpatterns = [
    path('avtosalonlar/', AvtosalonListApiView.as_view()    ),
    path('transportlar/', TransportListApiView.as_view()),
    path('create/', TransportCreateApiView.as_view()),
    path('delate/', TransportDeleteApiView.as_view()),
    path('edit/', TransportEditApiView.as_view()),

]