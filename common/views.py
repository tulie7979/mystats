from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from common.forms import UserForm

def logout_view(request):
    logout(request)
    # 'index'를 'pybo:index'로 수정
    return redirect('pybo:index')

def signup(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save() # 생성된 유저 객체를 바로 받음
            login(request, user) # 인증 절차를 생략하고 바로 로그인
            # 'index'를 'pybo:index'로 수정
            return redirect('pybo:index')
    else:
        form = UserForm()
    return render(request, 'common/signup.html', {'form': form})