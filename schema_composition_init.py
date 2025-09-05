import numpy as np
import matplotlib.pyplot as plt



def calcul_delta(c_ini, c_eq0,c_eq1,s):
    delta = 1/(1-s)*((np.linalg.norm(np.array(c_eq0) - np.array(c_ini)))/  np.linalg.norm(np.array(c_eq0) - np.array(c_eq1))-s)
    return delta

# Points exemple
c_ini_1 = np.array([0.591,0.394])
c_eq0_1 = np.array([0.600056,0.392136])
c_eq1_1 = np.array([0.023910,0.510693])

c_ini_2 = np.array([0.588,0.392])
c_eq0_2 = np.array([0.603498,0.38876])
c_eq1_2 = np.array([0.022844,0.510151])

c_ini_3 = np.array([0.582,0.388])
c_eq0_3 = np.array([0.610548,0.381839])
c_eq1_3 = np.array([0.020803,0.509110])


s = np.linspace(0,0.1,100)


K0_1 = np.array([1.4207, 1.6123, 1.9431]) 
K1_1 = np.array([6.4636,-9.8138, 22.7486])

K0_2 = np.array([1.4705, 1.6757, 1.9490]) 
K1_2 = np.array([6.9739,-12.6910, 30.2869])

K0_3 = np.array([2.3345, 2.6463, 3.0121]) 
K1_3 = np.array([10.4042,-21.0754, 44.4530])


s1 = 0.015
s2 = 0.025
s3 = 0.045

delta1 = calcul_delta(c_ini_1,c_eq0_1,c_eq1_1,s1)
delta2 = calcul_delta(c_ini_2,c_eq0_2,c_eq1_2,s2)
delta3 = calcul_delta(c_ini_3,c_eq0_3,c_eq1_3,s3)

c_ini_test = np.array([0.31,0.31])
K0_test = np.array([1,0,1])
K1_test = np.array([1,0,1])
c_eq0_test = np.array([0.3,0.3])
c_eq1_test = np.array([0.4,0.4])
s_test = 0.08
delta_test = calcul_delta(c_ini_test, c_eq0_test,c_eq1_test,s_test)


def mu(delta,ceq0,ceq1,K0,K1) :
    c_ini0 = (1-delta1)*delta1*ceq0 + delta1*ceq1
    c_ini1 = ceq1
    deltac0_ini = c_ini0-ceq0
    deltac1_ini = c_ini1-ceq1

    mu_iniA0 = K0[0]*deltac0_ini[0]+K0[1]*deltac0_ini[1]
    mu_iniB0 = K0[1]*deltac0_ini[0]+K0[2]*deltac0_ini[1]
    mu_ini0 = np.array([mu_iniA0,mu_iniB0])
    
    
    mu_iniA1 = K1[0]*deltac1_ini[0]+K1[1]*deltac1_ini[1]
    mu_iniB1 = K1[1]*deltac1_ini[0]+K1[2]*deltac1_ini[1]
    mu_ini1 = np.array([mu_iniA1,mu_iniB1])
    
    return mu_ini0, mu_ini1


mu_ini0_1,mu_ini1_1 = mu(delta1,c_eq0_1,c_eq1_1,K0_1,K1_1)

mu_ini0_2,mu_ini1_2 = mu(delta2,c_eq0_2,c_eq1_2,K0_2,K1_2)

mu_ini0_3,mu_ini1_3 = mu(delta3,c_eq0_3,c_eq1_3,K0_3,K1_3)

mu_ini0_test, mu_ini1_test = mu(delta_test,c_eq0_test,c_eq1_test,K0_test,K1_test)


print("mu0_1 = ",mu_ini0_1)
print("mu1_1 = ",mu_ini1_1)


print("mu0_2 = ",mu_ini0_2)
print("mu1_2 = ",mu_ini1_2)


print("mu0_3 = ",mu_ini0_3)
print("mu1_3 = ",mu_ini1_3)

print("mu0_test = ",mu_ini0_test)
print("mu1_test = ",mu_ini1_test)

