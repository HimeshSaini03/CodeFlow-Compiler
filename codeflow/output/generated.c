#include <stdio.h>
#include <string.h>

int main() {
    int x = 15;
    int result = 0;
    if ((x > 10)) {
        result = (x + 5);
    }
    else {
        result = (x - 5);
    }
    printf("%s %d\n", "Result:", result);
    return 0;
}
