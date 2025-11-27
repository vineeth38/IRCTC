from django.urls import path
from .import views
urlpatterns = [
  path("",view=views.sample),
  path("signUp/",view=views.sign_up),
  path("login/",view=views.login),
  path("trains_data/",view=views.trains_list),
  path("search/",view=views.search_trains),
  path("Booking_Process/",view=views.Booking_process)
]