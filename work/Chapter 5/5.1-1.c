#include <stdio.h>

int is_leap_year(int x);

int main()
{
    int year = 1600;
    if(is_leap_year(year) == 1)
        printf("%d is leap year.\n",year);
    else
        printf("%d is not leap year\n",year);
    return 0;
}

int is_leap_year(int x)
{
    if(x % 100 == 0 && x % 400 == 0)
        return 1;
    else if(x % 4 == 0)
        return 1;
    else
        return 0;
}