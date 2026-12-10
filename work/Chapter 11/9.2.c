#include <stdio.h>

#define LEN 5
int a[LEN];

enum check_type {  }

int check(int a[],int length, enum check_type check_type);
void my_insertion_sort(void);

void insertion_sort(void)
{
	int i, j, key;
	for (j = 1; j < LEN; j++) {
		printf("%d, %d, %d, %d, %d\n",
		       a[0], a[1], a[2], a[3], a[4]);
		key = a[j];
		i = j - 1;
		while (i >= 0 && a[i] > key) {
			a[i+1] = a[i];
			i--;
		}
		a[i+1] = key;
	}
	printf("%d, %d, %d, %d, %d\n",
	       a[0], a[1], a[2], a[3], a[4]);
}

int main(void)
{
    a[0] = 10;
    a[1] = 5;
    a[2] = 2;
    a[3] = 4;
    a[4] = 7;
	insertion_sort();
    printf("The check result return is : %d", );
    a[0] = 10;
    a[1] = 5;
    a[2] = 2;
    a[3] = 4;
    a[4] = 7;

	return 0;
}

// 下面是我的实现

void my_insertion_sort(void)
{
    int i;
}

int check(int a[],int length, enum check_type check_type)
{

}