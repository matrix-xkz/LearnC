#include <stdio.h>
#define N 7
#define M 5
int a[N] = {1, 2, 3, 4, 5, 6, 7};
int used[N] = {0};
int arrangeArray[N];
int selectArray[M];
int depth;

void arange(int a[], int length);
void print_array(int array[], int length);
void markRange(int start, int end, int mark);
void combinator(int a[], int length, int selectCount);

int main()
{
    used[N] = 0;
    depth = 0;
    //arange(a, N);
    combinator(a, N, M);
}


void combinator(int a[], int length, int selectCount)
{
    if (depth == selectCount)
    {
        print_array(selectArray, selectCount);
        return;
    }

    int i = 0;
    while (i < length)
    {
        if (used[i])
            i++;
        else
        {
            selectArray[depth] = a[i];
            markRange(depth, i, 1);
            depth++;
            combinator(a, length, selectCount);
            depth--;
            markRange(depth, i, 0);
            i++;
        }
    }

}


void arange(int a[], int length)
{
    if (depth == length)
    {
        print_array(arrangeArray, length);
        return;
    }
    
    int i = 0;
    while (i < length)
    {
        if (used[i])
            i++;
        else
        {
            arrangeArray[depth] = a[i];
            used[i] = 1;
            depth++;
            arange(a , length);
            depth--;
            used[i] = 0;
            i++;
        }
    }
}

void print_array(int array[], int length)
{
    int i = 0;
    while (i < length)
    {
        printf("%d ", array[i]);
        i++;
    }
    printf("\n");
    return;
}

void markRange(int start, int end, int mark)
{
    int k = 0;
    while (k <= end - start)
    {
        used[start + k] = mark;
        k++;
    }
    return;
}