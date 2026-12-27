from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.http import Http404
from django.shortcuts import redirect, render
from .models import Article


def archive(request):
    return render(request, 'archive.html', {"posts": Article.objects.all()})


def get_article(request, article_id):
    try:
        post = Article.objects.get(id=article_id)
        return render(request, 'article.html', {"post": post})
    except Article.DoesNotExist:
        raise Http404


def create_post(request):
    if not request.user.is_anonymous:
        if request.method == "POST":
            form = {
                'text': request.POST.get("text", "").strip(),
                'title': request.POST.get("title", "").strip(),
            }
            if form["text"] and form["title"]:
                if Article.objects.filter(title=form["title"]).exists():
                    form['errors'] = "Статья с таким названием уже существует"
                    return render(request, 'create_post.html', {'form': form})
                article = Article.objects.create(
                    text=form["text"],
                    title=form["title"],
                    author=request.user,
                )
                return redirect('get_article', article_id=article.id)
            form['errors'] = "Не все поля заполнены"
            return render(request, 'create_post.html', {'form': form})
        return render(request, 'create_post.html', {})
    raise Http404


def register(request):
    if request.method == "POST":
        form = {
            'username': request.POST.get("username", "").strip(),
            'email': request.POST.get("email", "").strip(),
            'password': request.POST.get("password", ""),
        }
        if form['username'] and form['email'] and form['password']:
            try:
                User.objects.get(username=form['username'])
                form['errors'] = "Пользователь с таким именем уже существует"
                return render(request, 'register.html', {'form': form})
            except User.DoesNotExist:
                user = User.objects.create_user(
                    form['username'],
                    form['email'],
                    form['password'],
                )
                login(request, user)
                return redirect('archive')
        form['errors'] = "Не все поля заполнены"
        return render(request, 'register.html', {'form': form})
    return render(request, 'register.html', {})


def user_login(request):
    if request.method == "POST":
        form = {
            'username': request.POST.get("username", "").strip(),
            'password': request.POST.get("password", ""),
        }
        if form['username'] and form['password']:
            user = authenticate(username=form['username'], password=form['password'])
            if user is not None:
                login(request, user)
                return redirect('archive')
            form['errors'] = "Такого аккаунта не существует или неверный пароль"
            return render(request, 'login.html', {'form': form})
        form['errors'] = "Не все поля заполнены"
        return render(request, 'login.html', {'form': form})
    return render(request, 'login.html', {})