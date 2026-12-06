#include <stdio.h>
struct complex_num {double a, b;};
struct complex_num complex_sub(struct complex_num x, struct complex_num y);
struct complex_num complex_add(struct complex_num x, struct complex_num y);

int main()
{
    struct complex_num t = {0, 7};
    if (t.a != 0)
        printf("%f", t.a);
    if (t.a != 0 && t.b != 0)
        printf("+");
    if (t.b != 0)
        printf("%fi", t.b);
    return 0;
}








struct complex_num complex_add(struct complex_num x, struct complex_num y)
{
    struct complex_num t = {0, 0};
    t.a = x.a + y.a;
    t.b = x.b + y.b;
    return t;
}

struct complex_num complex_sub(struct complex_num x, struct complex_num y)
{
    struct complex_num t = {0, 0};
    t.a = x.a + y.a;
    t.b = x.b + y.b;
    return t;
}