#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define N 10
#define DOWN 0
#define UP 10

int get_rand();

int main(void)
{
    srand(time(NULL));
	int histogram[UP - DOWN] = {0};
    int i = 0;
	while (i < N)
    {
        histogram[get_rand(0, 10)]++;
        i++;
    }

    

    int n = DOWN;
    while (n < (UP - DOWN))
    {
        printf(" %d ", n);
        n++;
    }
    printf("\n");

    int x, y = 0;
    while (y < N)
    {
        while (x < (UP - DOWN))
        {
            if (histogram[x] > y)
                printf(" * ");
            else
                printf("   ");
            x++;
        }
        printf("\n");
        y++;
        x = 0;
    }

    return 0;
}


/**
 * @brief 返回指定范围内的随机整数
 * @param x 随机整数下限
 * @param y 随机整数上限
 * 
 * @attention 上下限应该是不相等的一对值, 如果相等一样返回 -1
 * @return 返回一个随机的对应范围整数, 其中上下限是开区间, 如果错误返回 -1
 */
int get_rand(int x, int y)
{
    if(x > y || x == y)
        return -1;
    else
    {
        int i;
        i = ((rand() % (y - x)) + x);
        return i;
    }
}