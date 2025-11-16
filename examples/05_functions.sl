# Function examples

# Simple function to add two numbers
function add(int a, int b) : int {
    return a + b;
}

# Function to multiply two numbers
function multiply(int x, int y) : int {
    return x * y;
}

# Function to check if number is positive
function isPositive(int num) : bool {
    if (num > 0) {
        return true;
    } else {
        return false;
    }
}

# Test the functions
int result1 = add(5, 3);
print(result1);

int result2 = multiply(4, 7);
print(result2);

bool positive = isPositive(-5);
print(positive);

bool positive2 = isPositive(10);
print(positive2);
