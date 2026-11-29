import matplotlib.pyplot as plt
import math
import yaml

class Object:
    def __init__(self, m, k, delta, y):
        self.m = m
        self.k = k
        self.delta = delta
        self.y = y
        self.v = 0
        self.a = 0
        self.omega0 = (self.k/self.m)**0.5
   
    def acceleration(self):
        self.a = -self.omega0**2 * self.y - 2 * self.delta * self.v
             
    def step(self, dt):
        self.v += self.a * dt / 2
        self.y += self.v * dt
        self.acceleration()
        self.v += self.a * dt / 2
    def energy(self):
        p_e = self.k*self.y**2/2
        k_e = self.m*self.v**2/2
        return p_e + k_e

class Oscillator:
    def __init__(self, m, k, delta, y):
        self.body = Object(m, k, delta, y)
    def simulate(self, t, dt):
        self.body.acceleration()
        self.energy_hist = [self.body.energy()]
        self.y_hist = [self.body.y]
        self.v_hist = [self.body.v]
        self.a_hist = [self.body.a]
        self.t_hist = [0]
        steps = math.floor(t/dt)
        curr_t = 0
        for i in range(steps):
            self.body.step(dt)
            curr_t += dt
            self.energy_hist.append(self.body.energy())
            self.t_hist.append(curr_t)
            self.y_hist.append(self.body.y)
            self.v_hist.append(self.body.v)
            self.a_hist.append(self.body.a)
            
            
    def plot_yt(self):
        plt.figure()
        plt.plot(self.t_hist, self.y_hist)
        plt.xlabel("t, с")
        plt.ylabel("y, м")
        
    def plot_vt(self):
        plt.figure()
        plt.plot(self.t_hist, self.v_hist)
        plt.xlabel("t, с")
        plt.ylabel("v, м/с")
        
    def plot_Et(self):
        plt.figure()
        plt.plot(self.t_hist, self.energy_hist)
        plt.xlabel("t, с")
        plt.ylabel("E, Дж")
        
    def plot_yv(self):
        plt.figure()
        plt.plot(self.v_hist, self.y_hist)
        plt.xlabel("v, м/с")
        plt.ylabel("y, м")
    
        
with open("data.yaml", "r", encoding="utf-8") as file:
    data = yaml.safe_load(file)

osc = Oscillator(
    data["object"]["m"],
    data["object"]["k"],
    data["object"]["delta"],
    data["object"]["y"],
)
osc.simulate(data["simulation"]["t"], data["simulation"]["dt"])
osc.plot_yt()
osc.plot_vt() 
osc.plot_Et()    
osc.plot_yv()    
plt.show()  