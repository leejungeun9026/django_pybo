import markdown
from django import template
from django.utils.safestring import mark_safe

register = template.Library()

# 게시물 번호 계산을 위한 sub함수 생성
# 게시물 번호 = 전체건수 - 시작인덱스 - 현재인덱스 + 1 이런 공식을 적용해야함
# 장고에는 |add 필터는 있지만 |sub 처럼 빼기 필터가 없음
# |add 필터에는 숫자만 작성 가능하고 변수를 넣을 수 없음
# @register.filter 어노테이션을 사용하면 템플릿에서 {{}}}안에 필터로 사용할 수 있음
@register.filter
def sub(value, arg) :
  return value - arg


# 문자열을 HTML로 변환하는 함수 생성
# markdown 모듈과 mark_safe함수를 이용함
# nl2br : 줄바꿈을 <br>로 변경함
# fenced_code : 마크다운 소스코드 표현
@register.filter
def mark(value):
  extensions = ["nl2br", "fenced_code"]
  return mark_safe(markdown.markdown(value, extensions=extensions))