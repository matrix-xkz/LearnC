#include <stdio.h>

enum coordinate_type { RECTANGULAR = 1, POLAR };

int main(void)
{
	//int RECTANGULAR; //这样就可以正确显示, 因为int重新定义了一个在main代码块中的值, 相当于被覆盖了, 而且因为enum类型本质是int, 所以静态检查不会报出类型错误, 同时因为没有初始值, 所以最后出来的结果是不可预测的内存数字.
	printf("%d %d\n", RECTANGULAR, POLAR);
	return 0;
}
