#include <stdio.h>

int main()
{
    int x, y, z;
    x = 7;
    y = 2;
    z = 3;
    if (x<3 && y>3)
        printf("Test OK!\n");
    else if (x>=3 && y>=3)
        printf("Test OK!\n");
    else if (z>3 && x>=3)
        printf("Test OK!\n");
    //else if (z<=3 && y>=3)
    //    printf("Test OK!\n");
    else
        printf("Test failed!\n");
}