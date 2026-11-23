#include <stdio.h>
/*
习题: 
把这一段
```
if (x > 0 && x < 10);
else
	printf("x is out of range.\n");
```
改写成这种形式:
```
if (____ || ____)
	printf("x is out of range.\n");
```
*/

int previous(int x);
int after(int x);

int main()
{
    int x = 200;
    previous(x);
    after(x);
    return 0;
}

int previous(int x)
{
    if (x > 0 && x < 10);
    else
    	printf("x is out of range.\n");
}

int after(int x)
{
    if (x <= 0 || x >= 10)
    	printf("x is out of range.\n");
}