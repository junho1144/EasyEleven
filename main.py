from singleton import Singleton

print("=== 1. 동일 인스턴스 확인 ===")
a = Singleton.get_instance()
b = Singleton.get_instance()
print(f"a is b : {a is b}")
print(f"id(a)  : {id(a)}")
print(f"id(b)  : {id(b)}")

print("\n=== 2. 상태 공유 확인 ===")
print(f"변경 전 b.counter = {b.counter}")
a.counter = 10
print("a.counter = 10 으로 변경")
print(f"변경 후 b.counter = {b.counter}")

print("\n=== 3. 생성자 직접 호출 차단 확인 ===")
try:
    Singleton()
except RuntimeError as e:
    print(f"RuntimeError: {e}")
