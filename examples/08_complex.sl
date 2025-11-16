# Complex program combining multiple features

# Function to check if a number is prime
function isPrime(int n) : bool {
    if (n <= 1) {
        return false;
    }

    int i = 2;
    while (i * i <= n) {
        if (n % i == 0) {
            return false;
        }
        i = i + 1;
    }

    return true;
}

# Function to calculate power
function power(int base, int exp) : int {
    int result = 1;
    int i = 0;

    while (i < exp) {
        result = result * base;
        i = i + 1;
    }

    return result;
}

# Find and print first 10 prime numbers
int count = 0;
int num = 2;

while (count < 10) {
    if (isPrime(num)) {
        print(num);
        count = count + 1;
    }
    num = num + 1;
}

# Calculate powers of 2
int p = 0;
while (p <= 5) {
    int result = power(2, p);
    print(result);
    p = p + 1;
}
