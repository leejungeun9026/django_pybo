from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponseNotAllowed
from django.utils import timezone
from django.core.paginator import Paginator
from .models import Question
from .forms import QuestionForm, AnswerForm


# Create your views here.
# 게시판 리스트
def index(request) :
  # GET방식으로 호출된 url(page=1)에서 page를 가져올 때 사용함  
  page = request.GET.get('page','1') # 디폴트로 1 설정
  
  # 게시글을 생성일 내림차순으로 가져옴
  question_list = Question.objects.order_by('-create_date')

  # Paginator로 페이지당 게시글 수 설정
  # 첫번째 인자에 전체 게시글
  # 두번째 인자에 한 페이지당 보여줄 게시글 수
  paginator = Paginator(question_list, 10)

  # 페이징 객체를 생성함
  # 데이터 전체를 조회하지 않고 해당 페이지의 데이터만 조회하게 됨
  # 페이징 객체의 속성
  #   paginator.count: 전체 게시물 개수
  #   paginator.per_page:	페이지당 보여줄 게시물 개수
  #   paginator.page_range:	페이지 범위
  #   number:	현재 페이지 번호
  #   previous_page_number:	이전 페이지 번호
  #   next_page_number:	다음 페이지 번호
  #   has_previous:	이전 페이지 유무
  #   has_next:	다음 페이지 유무
  #   start_index: 현재 페이지 시작 인덱스(1부터 시작)
  #   end_index: 현재 페이지의 끝 인덱스(1부터 시작)
  page_obj = paginator.get_page(page)

  # 페이지 블록 표시
  window = 5
  half = window // 2

  current = page_obj.number
  total = paginator.num_pages

  start_page = max(1, current - half)
  end_page = min(total, current + half)

  # 처음/끝에서 부족한 개수를 반대쪽으로 채워서 항상 5개(가능하면)
  visible = end_page - start_page + 1
  if visible < window:
      emptyBlock = window - visible
      if start_page == 1:
          end_page = min(total, end_page + emptyBlock)
      elif end_page == total:
          start_page = max(1, start_page - emptyBlock)
  
  querydict = request.GET.copy()
  querydict.pop("page", None)
  base_qs = querydict.urlencode() 
  
  context = {
      "question_list": page_obj,  # Page 객체
      "start_page": start_page,
      "end_page": end_page,
      "base_qs": base_qs,         # page 외 파라미터 유지용
  }
  
  return render(request, 'pybo/question_list.html', context)


# 게시판 보기
def detail(request, question_id) :
  question = get_object_or_404(Question, pk=question_id)
  context = {'question': question}
  return render(request, 'pybo/question_detail.html', context)


# 답변 댓글 등록
def answer_create(request, question_id) :
  question = get_object_or_404(Question, pk=question_id)
  
  # POST
  if request.method == 'POST' :
    form = AnswerForm(request.POST)
    if form.is_valid() :
      answer = form.save(commit=False)
      answer.create_date = timezone.now()
      answer.question = question
      answer.save()
      return redirect('pybo:detail', question_id=question.id)
  # GET
  # 답변 등록은 POST방식만 사용되므로, GET요청시 오류 발생 처리
  else :
    return HttpResponseNotAllowed('Only POST is possible')

  context = {'question':question ,'form':form}
  return render(request, 'pybo/question_detail.html', context)


# 질문 게시글 등록
def question_create(request) :
  # POST
  if request.method == 'POST' :
    form = QuestionForm(request.POST)
    # QuestionForm(request.POST)
    # request.POST를 인수로 전달하여 form을 생성하면 QuestionForm에 있는 속성('subject','content')으로 자동 매핑되어 객체가 생성됨
    # request.POST에는 사용자가 입력한 내용이 담겨있음
    if form.is_valid() :
      # 폼 유효성 검사
      question = form.save(commit=False)
      # 폼에 저장된 데이터로 Question 데이터를 생성함, QuestionForm과 Question이 연결되어있기때문에 가능
      # commit=False는 임시저장을 의미, 임시저장하여 객체를 리턴받은 후 create_date 값을 설정한 뒤 저장하기 위함
      question.create_date = timezone.now()
      question.save()
      # POST성공은 무조건 redirect
      # redirect는 무조건 url패턴
      return redirect('pybo:index')
  # GET
  else :
    form = QuestionForm()

  # POST 성공이 아닌 결과는 render
  # render는 무조건 첫번째 인자가 request, 두번재 인자가 렌더할 템플릿 파일 경로
  context = {'form': form}
  return render(request, 'pybo/question_form.html', context)