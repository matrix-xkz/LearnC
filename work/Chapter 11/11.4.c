#include <stdio.h>
#define N 10

int a[N];

#include <stdio.h>

#define N 10 // 假设数组大小为10，可根据需要修改

int a[N]; // 全局数组

// 交换两个元素
void swap(int *x, int *y) {
    int temp = *x;
    *x = *y;
    *y = temp;
}

// 划分函数
int partition(int start, int end)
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

// 快速排序递归函数
void quicksort(int start, int end)
{
    int mid;
    if (end > start) {
        mid = partition(start, end);
        quicksort(start, mid - 1);
        quicksort(mid + 1, end);
    }
}

int main() {
    // 测试数据
    int test[N] = {5, 3, 8, 4, 2, 7, 1, 6, 9, 0};
    for (int i = 0; i < N; i++) {
        a[i] = test[i];
    }

    quicksort(0, N - 1);

    printf("Sorted array: ");
    for (int i = 0; i < N; i++) {
        printf("%d ", a[i]);
    }
    printf("\n");

    return 0;
}
