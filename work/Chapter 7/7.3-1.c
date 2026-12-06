#include <stdio.h>
#include <math.h>


enum coordinate_type { RECTANGULAR, POLAR };
struct complex_struct {
	enum coordinate_type t;
	double a, b;
    // We define that when number means POLAR, a is the length and b is the angle.
};

struct complex_struct make_from_real_img(double x, double y)
{
	struct complex_struct z;
	z.t = RECTANGULAR;
	z.a = x;
	z.b = y;
	return z;
}

struct complex_struct make_from_mag_ang(double r, double A)
{
	struct complex_struct z;
	z.t = POLAR;
	z.a = r;
	z.b = A;
	return z;
}

double real_part(struct complex_struct n)
{
    if (n.t == RECTANGULAR)
    {
        return n.a;
    }
    else if (n.t == POLAR)
    {
        return (n.a * cos(n.b));
    }
}

double img_part(struct complex_struct n)
{
    if (n.t == RECTANGULAR)
    {
        return n.b;
    }
    else if (n.t == POLAR)
    {
        return (n.a * sin(n.b));
    }
}

double magnitude(struct complex_struct n)
{
    if (n.t == RECTANGULAR)
    {
        return sqrt(n.a * n.a + n.b *n.b);
    }
    else if (n.t == POLAR)
    {
        return n.a;
    }
}

double angle(struct complex_struct n)
{
    if (n.t == RECTANGULAR)
    {
        return atan(n.b / n.a);
    }
    else if (n.t == POLAR)
    {
        return n.b;
    }
}

int main()
{
    struct complex_struct rectangular_num;
    rectangular_num = make_from_real_img(15, 24);
    struct complex_struct polar_num;
    polar_num = make_from_mag_ang(2, M_PI / 6);
    printf("The real part \tof first number is %f\n", real_part(rectangular_num));
    printf("The image part \tof first number is %f\n", img_part(rectangular_num));
    printf("The magnitude \tof first number is %f\n", magnitude(rectangular_num));
    printf("The angle \tof first number is %f\n", angle(rectangular_num));
    printf("The real part \tof second number is %f\n", real_part(polar_num));
    printf("The image part \tof second number is %f\n", img_part(polar_num));
    printf("The magnitude \tof second number is %f\n", magnitude(polar_num));
    printf("The angle \tof second number is %f\n", angle(polar_num));
    return 0;
}