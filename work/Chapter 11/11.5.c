#include <stdio.h>

#define N 10

int get_second_lowest(int *array, int length);
int order_statistic(int *a, int start, int end, int k);

int test1[N] = {3, 7, 1, 9, 4, 0, 8, 2, 6, 5};
int test2[N] = {8, 2, 5, 0, 9, 1, 6, 4, 7, 3};
int test3[N] = {0, 4, 9, 2, 7, 5, 1, 8, 3, 6};
int test4[N] = {6, 1, 8, 3, 0, 9, 4, 7, 2, 5};
int test5[N] = {5, 9, 2, 6, 1, 8, 0, 3, 7, 4};
int test6[N] = {1, 6, 4, 8, 3, 7, 5, 0, 9, 2};
int test7[N] = {9, 0, 7, 4, 6, 2, 8, 5, 1, 3};
int test8[N] = {2, 8, 3, 7, 5, 4, 9, 6, 0, 1};
int test9[N] = {4, 3, 0, 1, 8, 6, 7, 9, 5, 2};
int test10[N] = {7, 5, 6, 9, 2, 3, 1, 4, 8, 0};

int main()
{
    /*
    get_second_lowest(test1, N);
    get_second_lowest(test2, N);
    get_second_lowest(test3, N);
    get_second_lowest(test4, N);
    get_second_lowest(test5, N);
    get_second_lowest(test6, N);
    get_second_lowest(test7, N);
    get_second_lowest(test8, N);
    get_second_lowest(test9, N);
    get_second_lowest(test10, N);
    */
    printf("%d\n",order_statistic(test1, 0, 9, 0));
    return 0;
}

int partition(int *a, int start, int end)
{
    // 选取 a[start] 作为 pivot
    int pivot = a[start];
    int i = start;
    int j = end;

    while (i < j) {
        // 从右向左找第一个小于 pivot 的元素
        while (i < j && a[j] >= pivot) {
            j--;
        }
        if (i < j) {
            a[i] = a[j];
            i++;
        }

        // 从左向右找第一个大于 pivot 的元素
        while (i < j && a[i] <= pivot) {
            i++;
        }
        if (i < j) {
            a[j] = a[i];
            j--;
        }
    }

    // 将 pivot 放入最终位置
    a[i] = pivot;
    return i;
}

int order_statistic(int *a, int start, int end, int k)
{
	//用partition函数把序列分成两半，中间的pivot元素是序列中的第i个;
    int i;
    i = partition(a, start, end);
	if (k == i)
    {
		return a[i];
    }
	else if (k > i)
    {
		//从后半部分找出第k-i小的元素并返回;
        i = order_statistic(a, i + 1, end, k - i);
        return a[i];
    }
	else
    {
		//从前半部分找出第k小的元素并返回;
        i = order_statistic(a, start, i - 1, k);
        return a[i];
    }
}


int get_lowest(int *array, int length)
{
    int i = 0;
    int target = array[0];
    while (i < length)
    {
        if (target > array[i])
        {
            target = array[i];
        }
        i++;
    }
    printf("%d\n", target);
    return 0;
}

int get_second_lowest(int *array, int length)
{
    int i = 2;
    int a;
    int b;
    if (array[0] < array[1])
    {
        a = array[1];
        b = array[0];
    }
    else
    {
        a = array[0];
        b = array[1];
    }
    while (i < length)
    {
        if (array[i] < a && array[i] > b)
        {
            a = array[i];
        }
        else if (array[i] < b)
        {
            a = b;
            b = array[i];
        }
        i++;
    }
    printf("%d\n", a);
    return 0;
}