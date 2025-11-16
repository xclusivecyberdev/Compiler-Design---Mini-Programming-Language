# Loop examples

# While loop - count to 5
int counter = 0;
while (counter < 5) {
    print(counter);
    counter = counter + 1;
}

# Factorial using while loop
int n = 5;
int factorial = 1;
int i = 1;

while (i <= n) {
    factorial = factorial * i;
    i = i + 1;
}
print(factorial);

# For loop - sum of numbers 1 to 10
int sum = 0;
for (int j = 1; j <= 10; j = j + 1;) {
    sum = sum + j;
}
print(sum);
