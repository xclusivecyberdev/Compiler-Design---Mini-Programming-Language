# Factorial calculator - recursive and iterative

# Recursive factorial
function factorialRecursive(int n) : int {
    if (n <= 1) {
        return 1;
    } else {
        return n * factorialRecursive(n - 1);
    }
}

# Iterative factorial
function factorialIterative(int n) : int {
    int result = 1;
    int i = 1;

    while (i <= n) {
        result = result * i;
        i = i + 1;
    }

    return result;
}

# Test both implementations
int num = 6;

int recResult = factorialRecursive(num);
print(recResult);

int iterResult = factorialIterative(num);
print(iterResult);
