from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # ホーム（イベント一覧）
    path('', views.event_list, name='event_list'),
    path('events/', views.event_list, name='event_list'),  # イベント一覧への別URL

    # イベント追加・編集・削除
    path('events/new/', views.event_add, name='event_add'),
    path('events/edit/<int:event_id>/', views.event_edit, name='event_edit'),
    path('events/delete/<int:event_id>/', views.event_delete, name='event_delete'),

    # ログイン・ログアウト（Django組込みビュー）
    path('login/', auth_views.LoginView.as_view(template_name="login.html"), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # ユーザ登録
    path('signup/', views.signup, name='signup'),

    # お問い合わせフォーム
    path('contact/', views.contact, name='contact'),
]
