#include <stdio.h>
#include <assert.h>

#define LEN 8
int a[LEN] = { 1, 2, 2, 3, 5, 6, 8, 9 };

int is_sorted(void);
int mustbe(int start, int end, int number);
int contains(int n);
int binarysearch(int number);
int check_if_first(int targetbit);
double mysqrt(double y);

int main(void)
{
	//以下是第一题的部分
	printf("%d\n", check_if_first(binarysearch(2)) + 1);
	//以下是第二题的部分
	printf("%10f\n", mysqrt(4));
	printf("%10f\n", mysqrt(5));
	printf("%10f\n", mysqrt(6));
	printf("%10f\n", mysqrt(9));
	return 0;
}

int is_sorted(void)
{
	int i;
	for (i = 1; i < LEN; i++)
		if (a[i-1] > a[i])
			return 0;
	return 1;
}

int mustbe(int start, int end, int number)
{
	int i;
	for (i = 0; i < start; i++)
		if (a[i] == number)
			return 0;
	for (i = end+1; i < LEN; i++)
		if (a[i] == number)
			return 0;
	return 1;
}

int contains(int n)
{
	int i;
	for (i = 0; i < LEN; i++)
		if (a[i] == n)
			return 1;
	return 0;
}

int binarysearch(int number)
{
	int mid, start = 0, end = LEN - 1;

	assert(is_sorted()); /* Precondition */
	while (start <= end) {
		assert(mustbe(start, end, number)); /* Maintenance */
		mid = (start + end) / 2;
		if (a[mid] < number)
			start = mid + 1;
		else if (a[mid] > number)
			end = mid - 1;
		else {
			assert(mid >= start && mid <= end && a[mid] == number); /* Postcondition 1 */
			return mid;
		}
	}
	assert(!contains(number)); /* Postcondition 2 */
	return -1;
}

int check_if_first(int targetbit)
{
	int i = targetbit;
	while (1)
	{
		if (a[i] == a[i - 1])
		{
			i--;
		}
		else
		{
			break;
		}
	}
	return i;
}



// 另一个思路
// 这个题目这里可以卡BUG, 因为int整型的特性，只能储存正整数，所以这里可以看作是必定间隔整数的数列
// 也就是说，假设我找3的第一个，那么我可以选择找2的最大位，然后+1,也可以找到正确的位置，只不过这样似乎背离了出题原本的初衷

double mysqrt(double y)
{
	int i = 0;
	double start = 0;
	double end = y;
	while (i < 10)
	{
		if (((start + end) / 2) * ((start + end) / 2) <= y)
		{
			start = ((start + end) / 2);
		}
		else if (((start + end) / 2) * ((start + end) / 2) >= y)
		{
			end = ((start + end) / 2);
		}
		i++;
	}
	return start;
}

