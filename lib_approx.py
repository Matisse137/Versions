import numpy as np
from matplotlib import pyplot as plt

def initial_values(srt, stp, step):
    tab_x = np.arange(srt, stp, step)
    return ( tab_x, np.log(tab_x) - 1 )

def graphic_print(values):
    plt.plot(values[0], values[1], "r")
    plt.style.use("seaborn-v0_8-whitegrid")

    plt.show()

class Dichotomy:
    def __init__(self, a_min, b_max):
        if a_min > b_max:
            self.min = b_max
            self.max = a_min
        else:
            self.min = a_min
            self.max = b_max

    def reset_values(self, a_min, b_max):
        self.min = a_min
        self.max = b_max

    def calc_middle(self):
        return (self.min + self.max) / 2

    def log_calc(self, x):
        return np.log(x) - 1

    def opposed(self, nb1, nb2):
        return self.log_calc(nb1)*self.log_calc(nb2) < 0

    def choose_side(self, middle):
        if self.opposed(self.min, middle):
            self.max = middle
        else:
            self.min = middle

    def iteration_calc(self, iteration):   # Rechercher par dichotomie avec iteration ( exercice 2.2 ) 
        for i in range(iteration):
            middle = self.calc_middle()
            self.choose_side(middle)
        return (self.min, self.max, iteration)

    def tab_iteration_calc(self, iteration): # Rechercher par dichotomie avec iteration + valeurs trouvées ( exercice 2.1 ) 
        a_tab = [self.min]
        b_tab = [self.max]
        for i in range(iteration):
            middle = self.calc_middle()
            self.choose_side(middle)
            a_tab.append(self.min)
            b_tab.append(self.max)
        return a_tab, b_tab
        

    def iteration_calc_classic(self, epsilon): # Rechercher par dichotomie avec iteration ( exercice 2.3 )
        iter = 0
        while abs( self.min - self.max ) > epsilon:
            middle = self.calc_middle()
            self.choose_side(middle)
            iter += 1
        return (self.min, self.max, epsilon, iter)

    def exo2_1(self):
        a_tab, b_tab = self.tab_iteration_calc(50)
        for i in range(len(a_tab)):
            print(f"Pour i={i} : ai={a_tab[i]}; bi={b_tab[i]}")
        self.reset_values(1, 6)

    def exo2_2(self):
        temp = self.iteration_calc(20)
        print(f"Pour i={temp[2]} : ai={temp[0]}; bi={temp[1]}")
        self.reset_values(1, 6)

    def exo2_3(self):
        temp = self.iteration_calc_classic(10**-6)
        print(f"Pour epsilon={temp[2]} et i={temp[3]} : a={temp[0]}; b={temp[1]}")
        self.reset_values(1, 6)
        
class Newton:
    def __init__(self, x_zero):
        self.zero = x_zero

    def log_f(self, x):
        return np.log(x) - 1

    def log_f_prime(self, x):
        return 1 / x

    def graphic_print(self, x_tab, y_tab):
        plt.plot(x_tab, y_tab, "r")
        plt.style.use("seaborn-v0_8-whitegrid")

    def iteration_search(self, n):
        result_tab = [self.zero]
        last = self.zero
        temp = 0
        for i in range(n):
            temp = last - self.log_f(last) / self.log_f_prime(last)
            result_tab.append(temp)
            last = temp
        return (result, i)

    def iteration_search_n(self, n):
        last = self.zero
        for i in range(n + 1):
            last = last - self.log_f(last) / self.log_f_prime(last)
        return (last, n)
    
    def newton_final_calc(self, epsilon, x_tab = None, n = 0):
        if x_tab == None:
            x_tab = [float(self.zero)]
        temp = x_tab[len(x_tab) - 1] 
        if abs(self.log_f(temp)) < epsilon or n > 500:
            return (epsilon, x_tab, n)
        else:
            x_tab.append(float(temp - self.log_f(temp) / self.log_f_prime(temp)))
            return self.newton_final_calc(epsilon, x_tab, n + 1)


graphic_print(initial_values(1, 6, 0.5))
graphic_print(initial_values(1, 6, 0.05))
obj = Dichotomy(1, 6)
obj.exo2_1()
obj.exo2_2()
obj.exo2_3()
newton = Newton(1)
newton.newton_final_calc(10**-6)