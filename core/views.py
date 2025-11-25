from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.shortcuts import render, redirect
from jose import jwt

@login_required
def home(request):
    id_token = request.session.get("oidc_id_token")
    discipline = "(no claim)"
    decoded = {}
    username = request.user.username

    if id_token:
        decoded = jwt.get_unverified_claims(id_token)
        discipline = decoded.get("discipline", "(no claim)")
        username = decoded.get("name") or decoded.get("email") or username

    return render(
        request,
        "home.html",
        {"username": username, "discipline": discipline, "claims": decoded},
    )

def logout_view(request):
    logout(request)
    return redirect("/")
