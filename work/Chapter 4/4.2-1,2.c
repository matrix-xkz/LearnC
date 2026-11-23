#include <stdio.h>

int getsingle();
int getten();

int main()
{
    int a, b;
    int t = 46;
    a = getsingle(t);
    b = getten(t);
    printf("%d , %d\n",b ,a);
    return 0;
}

int getsingle(int x)
{
    int i;
    i = x % 10;
    return i;
}

int getten(int x)
{
    int i;
    i = x / 10;
    return i;
}

//第二题说让我打包,懒癌犯了 :D