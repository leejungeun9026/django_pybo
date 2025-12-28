from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from common.forms import UserForm

# Create your views here.
def logout_view(request) :
	logout(request)
	return redirect('index')

def signup(request) :
	# POST 요청
	if request.method == "POST":
		form = UserForm(request.POST)
		if form.is_valid():
			form.save()

			# form.cleaned_data: 입력값을 개별적으로 받을때
			username = form.cleaned_data.get('username')
			raw_password = form.cleaned_data.get('password1')

			# 신규 사용자 생성 후 로그인하기 위한 객체
			# authenticate, login함수는 django.contrib.auth 모듈의 함수
			# authenticate : 사용자 인증 담당(아이디, 비밀번호 일치 여부)
			# login : 로그인 담당, 사용자 세션 생성
			user = authenticate(username=username, password=raw_password)
			login(request, user)
			return redirect('index')
	# GET 요청일 경우 회원가입 페이지 렌더링
	else :
		form = UserForm()
	return render(request, 'common/signup.html', {'form':form})