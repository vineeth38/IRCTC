from django.urls import path
from .import views
urlpatterns = [
  path("signUp/",view=views.sign_up),
  path("login/",view=views.login),
  path("add-train/", view=views.add_train),
  path("trains_data/",view=views.trains_list),
  path("search/",view=views.search_trains),
  path("Booking_Process/",view=views.Booking_process)
]
