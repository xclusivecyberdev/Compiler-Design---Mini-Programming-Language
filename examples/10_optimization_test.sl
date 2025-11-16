# Test program for optimization passes

# Constant folding test
int a = 5 + 3;  # Should be optimized to: int a = 8;
int b = 10 * 2; # Should be optimized to: int b = 20;
int c = a + b;  # Should be optimized after constant propagation

# Dead code elimination test
int unused1 = 100;  # This might be eliminated if not used
int used = 42;
print(used);

# Constant propagation test
int x = 5;
int y = x + 10;  # x can be replaced with 5
int z = y * 2;   # y can be replaced with constant after propagation

print(z);

# Complex constant folding
int result = (5 + 3) * (10 - 2);  # Should be optimized to: int result = 64;
print(result);
