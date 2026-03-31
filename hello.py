# Hello World in Python - by Lana via Codespaces

def greet(name):
    return f"Hello, {name}! Welcome to the future of coding."

def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=' ')
        a, b = b, a + b
    print()

if __name__ == "__main__":
    print(greet("World"))
    print(greet("Architway"))
    print("\nFibonacci sequence (first 10):")
    fibonacci(10)
    print("\nThis file was created by Lana - browser-controlled, voice-orchestrated.")
