#include <stdio.h>
#include <math.h>

int get_oct_bit();
int get_count_of_sepcific();
int count_length();

int main()
{
    int low = 1;
    int high = 100;
    int count_digit = 9;
    int counter = 0;
    int num = low + counter - 1;
    while (num <= high){
        counter = counter + get_count_of_sepcific(num, count_digit);
        num++;
    }
    printf("The number from %d to %d have %d time(s) %d digital.\n", low, high, counter, count_digit);
    return 0;
}


/**
 * @brief 获取对应位数
 * 
 * 本函数可以处理十进制输入的数字,提取其对应位数的数码
 * 
 * @param x 待处理的数字
 * @param y 需要获取待处理的数字的第几位数字
 * @return 待处理数字对应位数的单个数码
 */
int get_oct_bit(int x , int y)
{
    int a = x;
    int up = pow(10, y);
    int down = pow(10, y - 1);
    int c = -1;
    c = a % up;
    c = c / down;
    return c;
    
}

/**
 * @brief 获取特定数码数量
 * 
 * 本函数用于获得特定数码在数字中的数量
 * 
 * @param x 待处理的数字
 * @param y 需要获得数量的数码
 * @return 该特定数码在数字的数量
 */
int get_count_of_sepcific(int x, int y)
{
    int length = 0;
    length = count_length(x);
    int round_counter = 1;
    int number_counter = 0;
    while (round_counter <= length)
    {
        if (get_oct_bit(x,round_counter) == y)
        {
            round_counter++;
            number_counter++;
        }
        else
        {
            round_counter++;
        }
        
    }
    return number_counter;
}


/**
 * @brief 用于获取数字的位数
 * 
 * @param x int类型, 待获得位数的数字
 * @return 返回一个int整型数字, 代表该数字的长度
 */
int count_length(int x)
{
    int num = x;
    int i = 0;
    if (num == 0)
    {
        return 1;
    }
    else
    {
        while (num != 0){
            num /= 10;
            i++;
        }
    }
    return i;
}