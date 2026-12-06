"""
The OAuth2 endpoints that projects use. Authorization goes through the
project consent view, which checks that the client belongs to an active
project; client registration and management are not exposed, because staff
create clients through project setup.
"""

from django.urls import path
from oauth2_provider import views

from private_sharing.views import AuthorizeOAuth2ProjectView

app_name = "oauth2_provider"

urlpatterns = [
    path("authorize/", AuthorizeOAuth2ProjectView.as_view(), name="authorize"),
    path("token/", views.TokenView.as_view(), name="token"),
    path("revoke_token/", views.RevokeTokenView.as_view(), name="revoke-token"),
    path("introspect/", views.IntrospectTokenView.as_view(), name="introspect"),
]
