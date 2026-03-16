from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpRequest
from .models import Anotacao
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout

@login_required(login_url='/login/')
def criar_anotacao(request:HttpRequest):
    if request.method == 'GET':
        anotacoes = Anotacao.objects.filter(usuario=request.user)
        context = {
            'anotacoes': anotacoes,
            'usuario': request.user
        }
        return render(request, 'criar_anotacao.html', context)
    elif request.method == 'POST':
        titulo = request.POST.get('titulo')
        descricao = request.POST.get('descricao')
        Anotacao.objects.create(
            titulo=titulo,
            descricao=descricao,
            usuario=request.user
        )
        return redirect('anotacoes:criar_anotacao')

@login_required(login_url='/login/')
def deletar(request, id):
    anotacao = get_object_or_404(Anotacao, id=id)
    print(anotacao)
    anotacao.delete()
    return redirect('anotacoes:criar_anotacao')

@login_required(login_url='/login/')
def editar(request:HttpRequest, id):
    anotacoes = get_object_or_404(Anotacao, id=id)
    if request.method == 'GET':
        context = {
            'anotacoes': anotacoes
        }
        return render(request, 'editar_anotacao.html', context)

    elif request.method == 'POST':
        anotacoes.titulo = request.POST.get('titulo')
        anotacoes.descricao = request.POST.get('descricao')

        anotacoes.save()
        return redirect('anotacoes:criar_anotacao')

def logar(request:HttpRequest):
    if request.method == 'GET':
        return render(request, 'login.html')
    else:
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('anotacoes:criar_anotacao')
        else:
            context = {
                'message': 'Não foi possivel encontrar esse usuario'
            }
            return render(request, 'login.html', context)


def cadastrar(request:HttpRequest):
    if request.method == 'GET':
        return render(request, 'cadastrar.html')
    else:
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        existe_espaco = username.split()
        if len(existe_espaco) > 1:
            context = {
                'message': 'Não pode ter espaço no username'
            }
            return render(request, 'cadastrar.html', context)
        

        user = User.objects.filter(username=username).first()

        if user:
            context = {
                'message': 'já existe um usuario com esse username'
            }
            return render(request, 'cadastrar.html', context)
        
        user = User.objects.create_user(username=username,
                    email=email,
                    password=password)
        user.save()
        return redirect('anotacoes:login')

@login_required(login_url='/login/')
def sair(request):
    logout(request)
    return redirect('anotacoes:login')

@login_required(login_url='/login/')
def config(request):
    return render(request, 'config.html')

@login_required(login_url='/login/')
def alterar_usuario(request:HttpRequest):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        existe_user = User.objects.filter(username=username).exclude(id=request.user.id).exists()
        if existe_user:
            context = {
                'message': 'Já existe um usuario com esse username'
            }
            return render(request, 'alterar_usuario.html', context)
        user = request.user
        user.username = username
        user.email = email

        if password:
            user.set_password(password)

        user.save()
        login(request, user)
        return redirect('anotacoes:configuracoes')

    return render(request, 'alterar_usuario.html')

@login_required(login_url=('anotacoes:login'))
def delete_user(request):
    user = request.user
    user.delete()
    return redirect('anotacoes:login')

# Create your views here.
