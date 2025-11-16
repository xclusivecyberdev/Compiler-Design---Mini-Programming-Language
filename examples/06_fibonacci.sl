# Fibonacci sequence calculator

function fibonacci(int n) : int {
    if (n <= 1) {
        return n;
    } else {
        return fibonacci(n - 1) + fibonacci(n - 2);
    }
}

# Calculate first 10 Fibonacci numbers
int i = 0;
while (i < 10) {
    int fib = fibonacci(i);
    print(fib);
    i = i + 1;
}
