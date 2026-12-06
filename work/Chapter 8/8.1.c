#include <stdio.h>

int array1[3] = {4, 5, 6};
int array2[3] = {0, 0, 0};
int copyArray(int array1[3], int array2[3]); // We define that direction is array1 -> array2
int printArray(char *arrayName ,int array[3]);

int main()
{
    printf("Before:\n");
    printArray("Array1", array1);
    printArray("Array2", array2);
    copyArray(array1, array2);
    printf("After:\n");
    printArray("Array1", array1);
    printArray("Array2", array2);
    return 0;

}

int copyArray(int array1[3], int array2[3])
{
    int i = 0;
    while (i < 3)
    {
        array2[i] = array1[i];
        i++;
    }
    return 0;
}

int printArray(char *arrayName ,int array[3])
{
    printf("%s\t=\t", arrayName);
    int i = 0;
    while (i < 3)
    {
        printf("%d\t", array[i]);
        i++;
    }
    printf("\n");
    return 0;
}