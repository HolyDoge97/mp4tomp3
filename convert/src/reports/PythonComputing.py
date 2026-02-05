# 계산 목록 (숫자1, 연산자, 숫자2)
calculations = [
  (10, '+', 5),
  (20, '-', 8),
  (6, '*', 7),
  (15, '/', 3),
  (8, '/', 0),  # 0으로 나누기
  (12, '%', 5)  # 잘못된 연산자
]

import operator
# 문자열 산술 연산자의 동작을 위한 mapping
calc_ops = {
  '+': operator.add,
  '-': operator.sub,
  '*': operator.mul,
  '/': operator.truediv
}
# 본 과자에서 허용하는 연산자 목록 정의
VALID_OPERATOR_LIST = ['+', '-', '*', "/"]

def calc_by_operator (num1, operator, num2):
  # 유효한 연산자인지 확인.
  is_valid_operator = any(operator == v_operator for v_operator in VALID_OPERATOR_LIST)
  # 유효하지 않은 연산자의 경우 콘솔에 메시지 출력 후 return
  if not is_valid_operator:
    print("잘못된 연산자입니다")
    return
  # 연산자가 나눗셈인지 확인
  is_operator_divide = operator == '/'
  # 연산자가 나눗셈이면서 뒷 항이 0이면 메시지 출력 후 return
  if is_operator_divide and num2 == 0:
    print("0으로 나눌 수 없습니다")
    return
  # 연산자와 값이 유효할 경우 실제 계산 진행
  result = calc_ops[operator](num1, num2)
  # 결과를 print처리
  print(f"{num1} {operator} {num2} = {result}")
  
print("계산 결과:")

for item in calculations:
  calc_by_operator(item[0], item[1], item[2])



