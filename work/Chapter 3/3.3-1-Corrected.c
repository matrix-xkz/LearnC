#include <stdio.h>

void increment(int x)
{
	x = x + 1;
}

//这里因为返回值不是void，就应该进行函数返回值类型的声明
int newincrement(int x)
{
	x = x + 1;
	return x;
}

int main(void)
{
	int i = 1, j = 2;
	i = newincrement(i);	/* i now becomes 2 */
	j = newincrement(j);	/* j now becomes 3 */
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
