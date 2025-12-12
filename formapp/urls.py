from django.urls import path
from .views import EntryListAPIView, EntryDetailAPIView, SubmitAllDraftsAPIView

urlpatterns = [
    # Matches: path('create/user', CreateUser.as_view()), style
    path('entries', EntryListAPIView.as_view()),
    path('entries/<int:pk>', EntryDetailAPIView.as_view()),
    path('entries/submit-all', SubmitAllDraftsAPIView.as_view()),
]