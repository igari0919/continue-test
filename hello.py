import sys

def hello():
    print("Hello, Continue! Nice to meet you!!")

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("0で割ることはできません")
    return a / b

if __name__ == "__main__":
    try:
        a = int(sys.argv[1])
        b = int(sys.argv[2])
        result = divide(a, b)
        print(result)
    except IndexError:
        print("エラー: 2つの数値を引数として指定してください")
        print("使い方: python hello.py <数値1> <数値2>")
    except ValueError as e:
        print(f"エラー: {e}")
    except Exception as e:
        print(f"予期しないエラーが発生しました: {e}")