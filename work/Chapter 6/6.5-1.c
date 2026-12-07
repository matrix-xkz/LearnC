#include <stdio.h>

int main(void)
{
	int i, j;
	for (i = 1; i <= 9; i++) {
		for (j = 1; j <= i; j++)
			printf("%d * %d = %d\t", i, j, i * j);
		printf("\n");
	}
	return 0;
}

//没有严格按照教程改,前面写上原式和使用制表符是我的个人喜好:D
