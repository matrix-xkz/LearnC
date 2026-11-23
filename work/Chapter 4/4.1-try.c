//测试一下布尔型在C语言里面的定义

#include <stdio.h>

int testboolean()
{
    int i, j, k;
    i = 3;
    j = 4;
    k = ( i != j );
    printf("%d \n",k);
    return 0;
}

int main()
{
    testboolean();
    return 0;
}