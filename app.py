from calc import add, divide

print("add(2, 3) =", add(2, 3))
print("divide(10, 2) =", divide(10, 2))

# エラー確認
try:
    divide(10, 0)
except ValueError as e:
    print("error:", e)