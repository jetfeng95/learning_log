"""定义learning_logs的URL模式"""
from django.urls import path
from . import views

app_name = 'learning_logs'
urlpatterns = [
    path(r'', views.index, name='index'),
    path(r'topics/', views.topics, name='topics'),
    path(r'topics/<int:topic_id>/', views.topic, name='topic'),
    path(r'new_topic/', views.new_topic, name='new_topic'),
    path(r'new_entry/(?p<topic_id>\d+)', views.new_entry, name='new_entry'),
    path(r'edit_entry/<entry_id>/', views.edit_entry, name='edit_entry'),
]