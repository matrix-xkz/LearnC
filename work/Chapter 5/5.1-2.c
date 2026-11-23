#include <stdio.h>
#include <math.h>

double myground(double x);

int main()
{
    printf("%f\n",myground(10.0));
    printf("%f\n",myground(10.1));
    printf("%f\n",myground(10.2));
    printf("%f\n",myground(10.3));
    printf("%f\n",myground(10.4));
    printf("%f\n",myground(10.5));
    printf("%f\n",myground(10.6));
    printf("%f\n",myground(10.7));
    printf("%f\n",myground(10.8));
    printf("%f\n",myground(10.9));
    printf("%f\n",myground(11.0));
    return 0;
}

double myground(double x)
{
    double base, flow;
    base = floor(x);
    flow = x - base;
    if (flow < 0.5)
        return base;
    else
        return (base + 1.0);

}