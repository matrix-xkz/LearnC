#include <stdio.h>

int diamond(int n, char *charac);
int diamond_column(int n, int m,char *charac);

int main()
{
    char* t = "*";
    diamond(5, t);
    return 0;
}


/**
 * @brief 打印一个菱形星
 * 
 * @param n 打印的宽度,这里的数应该是奇数
 * @param charac 打印使用的符号
 * 
 * @attention `n`应当采用一个奇数,如果是偶数会出现打印错误!
 * 
 * @return 本函数没有有意义返回值,直接在终端输出
 */
int diamond(int n, char *charac)
{
    int i = 0; //行计数
    while (i < n)
    {
        if (i + 1 <= (n / 2) + 1)
        {
            diamond_column(n, i + 1, charac);
        }
        else
        {
            diamond_column(n, n - i, charac);
        }
        i++;
    }
    return 0;
}

/**
 * @brief 打印一个菱形星的一行
 * 
 * @param n 打印的宽度,这里的数应该是奇数
 * @param m 打印第几行
 * @param charac 打印使用的符号
 * 
 * @attention `n`应当采用一个奇数,如果是偶数会出现打印错误!
 * 
 * @return 本函数没有有意义返回值,直接在终端输出
 */
int diamond_column(int n, int m,char *charac)
{
    int i = 0;
    while (i < n)
    {
        if ((n / 2) - m < i && i < (n / 2) + m)
            printf("|%c\t", *charac);
        else 
            printf("|\t");
        i++;
    }
    printf("\n");
    return 0;
}