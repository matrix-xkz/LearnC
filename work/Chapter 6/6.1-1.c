#include <stdio.h>
#include <math.h>

int get_GDB(int x, int y);
int Fibonacci(int x);

int main()
{
    int a;
    int b = 10;
    a = Fibonacci(b);
    printf("The %dth number in Finbonacci is %d\n",b,a);
    int c,d;
    c = 20;
    d = 5;
    int t;
    t = get_GDB(c,d);
    printf("The GDB of %d and %d is %d\n",c,d,t);
    return 0;
}


int get_GDB(int x, int y)
{
    int a = x;
    int b = y;
    int c;
    while (!(a % b ==0))
    {
        c = a % b;
        a = b;
        b = c;
    }
    return b;
}


int Fibonacci(int x)
{
    if (x < 0)
        return -1;
    else if (x == 0)
        return 0;
    else if (x == 1)
        return 0;
    else if (x > 1)
    {
        int i = 2;
        int b = 1;
        int c = 2;
        int d = 0;
        while (!(i == x))
        {
            b = b + c;
            d = b;
            b = c;
            c = d;
            i++;
        }
        return c;
    }
}