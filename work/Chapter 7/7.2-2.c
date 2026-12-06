#include <stdio.h>

// 犯傻了, 都是分数了还double
struct rational {int a, b;};
struct rational make_rational(double a, double b);
struct rational add_rational(struct rational a, struct rational b);
struct rational sub_rational(struct rational a, struct rational b);
struct rational mul_rational(struct rational a, struct rational b);
struct rational div_rational(struct rational a, struct rational b);
struct rational print_rational(struct rational a);
struct rational simplize_rational(struct rational x);
int get_GDC(int x, int y);

// We define that the number is "a / b"

int main(void)
{
    struct rational a = make_rational(1, 8); /* a=1/8 */
    struct rational b = make_rational(-1, 8); /* b=-1/8 */
    print_rational(add_rational(a, b));
    print_rational(sub_rational(a, b));
    print_rational(mul_rational(a, b));
    print_rational(div_rational(a, b));

    return 0;
}

struct rational make_rational(double a, double b)
{
    struct rational t = {a, b};
    return t;
}

struct rational add_rational(struct rational a, struct rational b)
{
    struct rational t;
    t.a = a.a * b.b + a.b * b.a;
    t.b = a.b * b.b;
    t = simplize_rational(t);
    return t;
}

struct rational sub_rational(struct rational a, struct rational b)
{
    struct rational t;
    t.a = a.a * b.b - a.b * b.a;
    t.b = a.b * b.b;
    t = simplize_rational(t);
    return t;
}

struct rational mul_rational(struct rational a, struct rational b)
{
    struct rational t;
    t.a = a.a * b.a;
    t.b = a.b * b.b;
    t = simplize_rational(t);
    return t;
}

struct rational div_rational(struct rational a, struct rational b)
{
    struct rational t;
    t.a = a.a * b.b;
    t.b = a.b * b.a;
    t = simplize_rational(t);
    return t;
}

struct rational simplize_rational(struct rational x)
{
    struct rational t;
    int a;
    a = get_GDC(x.a, x.b);
    t.a = x.a / a;
    t.b = x.b / a;
    return t;
}

struct rational print_rational(struct rational a)
{
    if (a.b < 0 && a.a * a.b <= 0)
    {
        a.a = -a.a;
        a.b = -a.b;
    }
    if (a.a == 0)
        printf("The number is 0\n", a.a, a.b);
    if (a.b == 0)
        printf("Input is valid, denominator shouldn't be zero");
    if (a.a != 0 && a.b != 0)
        printf("The number is %d / %d\n", a.a, a.b);
}

int get_GDC(int x, int y)
{
    int a, b;
    a = x;
    b = y;
    if (a % b == 0)
        return b;
    else
        get_GDC(b , a % b);
}

