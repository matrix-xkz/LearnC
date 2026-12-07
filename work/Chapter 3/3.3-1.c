#include <stdio.h>

void increment(int x)
{
	x = x + 1;
}

int main(void)
{
	int i = 1, j = 2;
	increment(i);		/* i now becomes 2 */
	increment(j);		/* j now becomes 3 */
	/*从理论上来讲，这样并不能改变i和j的值，因为传入的参数没有返回给main，导致仅仅是算出来了，而并没有储存进main定义的变量之中，如果想让他变成正常状况的话，可以添加以下代码 */
	/*
	   //假设increment采用了返回值
	   i = increment(i);
	   j = increment(j);
	   //这样出来的代码理应是正常的加一
	 */
	printf("%d,%d", i, j);
	return 0;
}
