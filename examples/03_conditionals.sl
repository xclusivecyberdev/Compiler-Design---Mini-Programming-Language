# Conditional statements
int age = 25;

if (age >= 18) {
    print("You are an adult");
} else {
    print("You are a minor");
}

int score = 85;

if (score >= 90) {
    print("Grade: A");
} else {
    if (score >= 80) {
        print("Grade: B");
    } else {
        if (score >= 70) {
            print("Grade: C");
        } else {
            print("Grade: F");
        }
    }
}

# Boolean expressions
bool isRaining = true;
bool hasUmbrella = false;

if (isRaining and not hasUmbrella) {
    print("You will get wet!");
}
