#include <stdio.h>
#include <string.h>

int main() {
    int n = 10;
    int sum = 0;
    int i = 1;
    int limit = 50;
    printf("%s %d\n", "Calculating sum from 1 to", n);
    while ((i <= n)) {
        sum = (sum + i);
        i = (i + 1);
    }
    printf("%s %d\n", "Total sum is:", sum);
    if ((sum > limit)) {
        printf("%s %d\n", "Sum exceeds limit of", limit);
    }
    else {
        printf("%s\n", "Sum is within limit");
    }
    return 0;
}
