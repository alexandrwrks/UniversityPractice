"""6, вариант 16: линейный, квадратичный и натуральный кубический сплайны."""
import numpy as np

from plotting import plot

X = [7.349, 0.8175, 8.47, 3.596, 0.944, 1.884, 9.134, 3.103, 3.415, 2.723]
Y = [-1.897, 1.09, -7.961, -3.046, 3.104, 1.37, -7.672, -2.182, 0.9532, -0.3852]


def fit(x,y):
    h = np.diff(x)
    slopes = np.diff(y)/h
    linear = np.column_stack((y[:-1],slopes,np.zeros((len(h),2))))

    # У первого квадратичного участка нулевая кривизна.
    velocity = np.empty(len(x))
    velocity[0] = slopes[0]
    for i,slope in enumerate(slopes):
        velocity[i+1] = 2*slope-velocity[i]
    quadratic = np.column_stack((y[:-1],velocity[:-1],(slopes-velocity[:-1])/h,
                                 np.zeros(len(h))))

    # Естественные граничные условия: S″(x_min)=S″(x_max)=0.
    system = np.diag(2*(h[:-1]+h[1:])) + np.diag(h[1:-1],1) + np.diag(h[1:-1],-1)
    second = np.r_[0,np.linalg.solve(system,6*np.diff(slopes)),0]
    cubic = np.column_stack((y[:-1],slopes-h*(2*second[:-1]+second[1:])/6,
                             second[:-1]/2,np.diff(second)/(6*h)))
    return linear, quadratic, cubic


def evaluate(x, coefficients, points):
    idx = np.clip(np.searchsorted(x,points,side="right")-1,0,len(x)-2)
    dx = points-x[idx]
    a,b,c,d = coefficients[idx].T
    return a+dx*(b+dx*(c+dx*d))


def main():
    x,y = np.array(sorted(zip(X,Y))).T
    mesh = np.linspace(x[0],x[-1],1000)
    names = ("Линейный","Квадратичный","Кубический")
    colors = ("#4e7279","#b56338","#265b8e")
    curves = []
    for degree, (name, color, coeff) in enumerate(zip(names,colors,fit(x,y)),1):
        err = np.max(np.abs(evaluate(x,coeff,x)-y))
        assert err < 1e-10
        a,b,c,d = coeff.T
        h = np.diff(x)
        if degree >= 2:
            assert np.allclose((b+2*c*h+3*d*h*h)[:-1],b[1:])
        if degree == 3:
            assert np.allclose((2*c+6*d*h)[:-1],2*c[1:])
            assert np.allclose([2*c[0],(2*c+6*d*h)[-1]],0)
        curves.append((name,mesh,evaluate(x,coeff,mesh),color))
        print(f"{name}: ошибка в узлах {err:.2e}; S(5) = {evaluate(x,coeff,np.array([5.0]))[0]:.9f}")
    low = min(line[2].min() for line in curves)
    high = max(line[2].max() for line in curves)
    print(plot("10_splines",curves,(x[0],x[-1]),(min(0,low)-1, high+1),nodes=(x,y)))


if __name__ == "__main__":
    main()
