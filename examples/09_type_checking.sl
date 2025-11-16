# Type checking examples

# Basic type declarations
int myInt = 42;
float myFloat = 3.14;
string myString = "Hello";
bool myBool = true;

# Type compatibility - int to float is allowed
float result = myInt + myFloat;
print(result);

# Function with type checking
function calculateArea(float width, float height) : float {
    return width * height;
}

float area = calculateArea(5.0, 3.0);
print(area);

# Boolean logic
bool a = true;
bool b = false;
bool andResult = a and b;
bool orResult = a or b;
bool notResult = not a;

print(andResult);
print(orResult);
print(notResult);
