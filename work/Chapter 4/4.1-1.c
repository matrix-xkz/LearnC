#include <stdio.h>

int main()
{
    int x = -1;
    //if (x > 0);   问题就出在这个分号上,在C语言中,分号代表分割了一个语句,这个时候的`if`就是一个没有任何执行能力的空语句,只需要拿掉分号就可以恢复正常
    if (x > 0)
	    printf("x is positive.\n");
}