#include <stdio.h>

int diamond();

int main()
{
    return 0;
}


/**
 * @brief 打印一个菱形星
 * 
 * @param x 打印的宽度,这里的数应该是奇数
 * @param charac 打印使用的符号
 * 
 * @attention `x`应当采用一个奇数,如果是偶数会出现打印错误!
 * 
 * @return 本函数没有返回值,直接在终端输出
 */
int diamond(int x, char charac)
{
    int i = 1; //行计数
    int j = 1; //列计数
    while(1)
    {
        while(1)
        {
            printf("%s\t", charac);
        }
    }
    return 0;
}