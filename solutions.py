# Задание 1. Изоморфизмы
def is_isomorphic(s: str, t: str) -> bool:
  """
  Проверяет, являются ли строки s и t изоморфными.
  Строки изоморфны, если существует биективное (взаимно однозначное)
  соответствие между символами s и символами t, сохраняющее порядок.
  Сложность:
    Время:  O(n) - один проход по строкам длины n.
    Память: O(k) - k = размер алфавита (число уникальных символов),на практике ограничено константой.
  """
  if len(s) != len(t):
    return False
  map_s_to_t = {}
  map_t_to_s = {}
  for cs, ct in zip(s, t):
    if cs in map_s_to_t:
      if map_s_to_t[cs] != ct:
        return False
      else:
        map_s_to_t[cs] = ct
      if ct in map_t_to_s:
        if map_t_to_s[ct] != cs:
          return False
      else:
        map_t_to_s[ct] = cs
  return True

# Задание 2. Натуральная последовательность
def missing_number(nums: list[int]) -> int:
  """
  Находит единственное отсутствующее число в последовательности 1..N,
  где N = len(nums) + 1.
  Идея: сумма чисел 1..N равна N*(N+1)/2. Разница между ожидаемой
  суммой и фактической суммой массива и есть пропущенное число.
  Сложность:
    Время:  O(n) - один проход для подсчёта суммы.
    Память: O(1) - без дополнительных структур данных.
  """
  n = len(nums) + 1
  expected_sum = n * (n + 1) // 2
  actual_sum = sum(nums)
  return expected_sum - actual_sum

# Задание 3. Факторизация
def prime_factors(n: int) -> list[int]:
  """
  Возвращает список простых множителей числа n (метод пробного деления).
  Сложность:
    Время:  O(sqrt(n)) — внешний цикл идёт до sqrt(n).
    Память: O(log n)  — длина результирующего списка.
  """
  factors = []
  d = 2
  while d * d <= n:
    while n % d == 0:
      factors.append(d)
      n //= d
    d += 1
  if n > 1:
    factors.append(n)
  return factors

# Задание 1
s, t = "paper", "title"
print("is_isomorphic('paper', 'title')", is_isomorphic(s, t))  # True
print("is_isomorphic('foo', 'bar')", is_isomorphic("foo", "bar"))  # False
print("is_isomorphic('badc', 'baba')", is_isomorphic("badc", "baba"))  # False

# Задание 2
nums = [1, 2, 3, 4, 5, 6, 8, 9, 10, 11]
print("missing_number", missing_number(nums))  # 7

# Задание 3
n = 56
print("prime_factors(56)", prime_factors(n))  # [2, 2, 2, 7]
print("prime_factors(97)", prime_factors(97))  # [97] (простое число)
print("prime_factors(1)", prime_factors(1))  # []
