#include <stdio.h>

int get_GDC(int x, int y);
int Fibonacci(int n);


int main()
{
    int p;
    int a = 20;
    int b = 300;
    p = get_GDC(a,b);
    printf("The GDC of %d and %d is : %d\n",a,b,p);
    int c = 5;
    int d;
    d = Fibonacci(c);
    printf("The %dth number in Fibonacci is : %d\n",c,d);
    return 0;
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

int Fibonacci(int n)
{
    int a = n;
    if (a == 0 || a == 1)
        return 1;
    else if (a > 1)
    {
        int p;    
        p = Fibonacci(a - 1) + Fibonacci(a - 2);
        return p;
    }
}