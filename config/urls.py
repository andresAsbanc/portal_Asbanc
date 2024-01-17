from django.conf import settings
from django.urls import include, path
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.views import defaults as default_views
from django.views.generic.base import RedirectView
from app.users import views

admin.autodiscover()

urlpatterns = [
                  path('', RedirectView.as_view(url='/admin')),
                  path("admin/", admin.site.urls),
                  path("accounts/profile/", RedirectView.as_view(url='/admin')),
                  path('useraudit/', include('useraudit.urls', namespace="useraudit")),
                  path("ckeditor/", include("ckeditor_uploader.urls")),
                  # Your stuff: custom urls includes go here
                  path('api/', include('api.urls', namespace="api-backend")),
                  # Forget Password
                  path('password-reset/',
                       views.PasswordResetView.as_view(
                           subject_template_name='passwords/password_reset_subject.txt',
                           email_template_name='passwords/password_reset_email.html',
                       ),
                       name='password_reset'),
                  path('password-reset/done/',
                       auth_views.PasswordResetDoneView.as_view(
                       ),
                       name='password_reset_done'),
                  path('password-reset-confirm/<uidb64>/<token>/',
                       auth_views.PasswordResetConfirmView.as_view(
                       ),
                       name='password_reset_confirm'),
                  path('password-reset-complete/',
                       auth_views.PasswordResetCompleteView.as_view(
                       ),
                       name='password_reset_complete'),
                  # path('_nested_admin/', include('nested_admin.urls')),

              ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEBUG:
    # This allows the error pages to be debugged during development, just visit
    # these url in browser to see how these error pages look like.
    urlpatterns += [
        path(
            "400/",
            default_views.bad_request,
            kwargs={"exception": Exception("Bad Request!")},
        ),
        path(
            "403/",
            default_views.permission_denied,
            kwargs={"exception": Exception("Permission Denied")},
        ),
        path(
            "404/",
            default_views.page_not_found,
            kwargs={"exception": Exception("Page not Found")},
        ),
        path("500/", default_views.server_error),
    ]
    if "debug_toolbar" in settings.INSTALLED_APPS:
        import debug_toolbar

        urlpatterns = [path("__debug__/", include(debug_toolbar.urls))] + urlpatterns
