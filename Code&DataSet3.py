import numpy as np
from scipy.stats import norm
import matplotlib.pyplot as plt
import random


# Indices
n_products = 3
I = [0, 1, 2]
n_sites = 4
S = [0, 1, 2, 3]
n_retailers = 5
R = [0, 1, 2, 3, 4]
n_customers = 6
C = [0, 1, 2, 3, 4, 5]
n_periods = 5
T = [0, 1, 2, 3, 4]

# FC(i,s): Fixed cost


FC = np.array([[41, 41, 41, 41],
               [43, 43, 43, 43],
               [46, 46, 46, 46]])

# PC(i,s): Production cost

PC = np.array([[23, 23, 23, 23],
               [25, 25, 25, 25],
               [27, 27, 27, 27]])


# CAP(i,s,t): Production Capacity

CAP = np.array([[[1000, 1000, 1000, 1000, 1000], [1000, 1000, 1000, 1000, 1000], [1000, 1000, 1000, 1000, 1000], [1000, 1000, 1000, 1000, 1000]],
                [[1000, 1000, 1000, 1000, 1000], [1000, 1000, 1000, 1000, 1000], [1000, 1000, 1000, 1000, 1000], [1000, 1000, 1000, 1000, 1000]],
                [[1000, 1000, 1000, 1000, 1000], [1000, 1000, 1000, 1000, 1000], [1000, 1000, 1000, 1000, 1000], [1000, 1000, 1000, 1000, 1000]]])


# IPM(s,t): Inventory holding capacity at plant

IPM = np.array([[6000, 6000, 6000, 6000, 6000],
                [6000, 6000, 6000, 6000, 6000],
                [6000, 6000, 6000, 6000, 6000],
                [6000, 6000, 6000, 6000, 6000]])

# IRM(r,t): Inventory holding capacity of retailer

IRM = np.array([[9000, 9000, 9000, 9000, 9000],
                [9000, 9000, 9000, 9000, 9000],
                [9000, 9000, 9000, 9000, 9000],
                [9000, 9000, 9000, 9000, 9000],
                [9000, 9000, 9000, 9000, 9000]])


# hp(i,s): Inventory holding cost of product i at plant s

hp = np.array([[0.95, 0.95, 0.95, 0.95],
               [0.70, 0.70, 0.70, 0.70],
               [0.45, 0.45, 0.45, 0.45]])

# hr(i,r): Inventory holding cost of product i at retailer r

hr = np.array([[0.75, 0.75, 0.75, 0.75, 0.75],
               [0.60, 0.60, 0.60, 0.60, 0.60],
               [0.55, 0.55, 0.55, 0.55, 0.55]])

# tc(i,s,r): Transportation cost of product i from plant s to retailer r

tc = np.array([[[1.60, 1.60, 1.60, 1.60, 1.60], [1.40, 1.40, 1.40, 1.40, 1.40], [1.20, 1.20, 1.20, 1.20, 1.20], [1.50, 1.50, 1.50, 1.50, 1.50]],
               [[1.50, 1.50, 1.50, 1.50, 1.50], [1.25, 1.25, 1.25, 1.25, 1.25], [1.10, 1.10, 1.10, 1.10, 1.10], [1.40, 1.40, 1.40, 1.40, 1.40]],
               [[1.30, 1.30, 1.30, 1.30, 1.30], [1.20, 1.20, 1.20, 1.20, 1.20], [1.05, 1.05, 1.05, 1.05, 1.05], [1.45, 1.45, 1.45, 1.45, 1.45]]])

# ts(i,r,c): Transportation cost of product i from retailer to end customer c

ts = np.array([[[1.30, 1.30, 1.30, 1.30, 1.30, 1.30], [1.05, 1.05, 1.05, 1.05, 1.05, 1.05], [0.85, 0.85, 0.85, 0.85, 0.85, 0.85], [0.95, 0.95, 0.95, 0.95, 0.95, 0.95], [1.10, 1.10, 1.10, 1.10, 1.10, 1.10]],
               [[1.10, 1.10, 1.10, 1.10, 1.10, 1.10], [0.90, 0.90, 0.90, 0.90, 0.90, 0.90], [0.80, 0.80, 0.80, 0.80, 0.80, 0.80], [1.05, 1.05, 1.05, 1.05, 1.05, 1.05], [1.20, 1.20, 1.20, 1.20, 1.20, 1.20]],
               [[1.00, 1.00, 1.00, 1.00, 1.00, 1.00], [0.70, 0.70, 0.70, 0.70, 0.70, 0.70], [0.60, 0.60, 0.60, 0.60, 0.60, 0.60], [0.80, 0.80, 0.80, 0.80, 0.80, 0.80], [1.15, 1.15, 1.15, 1.15, 1.15, 1.15]]])

# IS(i,r,c): Customer shortage cost of product i from retailer r at end customer c

IS = np.array([[[40, 40, 40, 40, 40, 40], [40, 40, 40, 40, 40, 40], [40, 40, 40, 40, 40, 40], [40, 40, 40, 40, 40, 40], [40, 40, 40, 40, 40, 40]],
               [[50, 50, 50, 50, 50, 50], [50, 50, 50, 50, 50, 50], [50, 50, 50, 50, 50, 50], [50, 50, 50, 50, 50, 50], [50, 50, 50, 50, 50, 50]],
               [[30, 30, 30, 30, 30, 30], [30, 30, 30, 30, 30, 30], [30, 30, 30, 30, 30, 30], [30, 30, 30, 30, 30, 30], [30, 30, 30, 30, 30, 30]]])

# w(i,s,r): Unit selling price of product i from plant s to retailer r

w = np.array([[[80, 80, 80, 80, 80], [90, 90, 90, 90, 90], [100, 100, 100, 100, 100], [95, 95, 95, 95, 95]],
              [[80, 80, 80, 80, 80], [90, 90, 90, 90, 90], [100, 100, 100, 100, 100], [95, 95, 95, 95, 95]],
              [[80, 80, 80, 80, 80], [90, 90, 90, 90, 90], [100, 100, 100, 100, 100], [95, 95, 95, 95, 95]]])

# o(i,r,c): Unit selling price of product i from retailer r to end customer c

o = np.array([[[130, 130, 130, 130, 130, 130], [140, 140, 140, 140, 140, 140], [160, 160, 160, 160, 160, 160], [150, 150, 150, 150, 150, 150], [170, 170, 170, 170, 170, 170]],
              [[130, 130, 130, 130, 130, 130], [140, 140, 140, 140, 140, 140], [160, 160, 160, 160, 160, 160], [150, 150, 150, 150, 150, 150], [170, 170, 170, 170, 170, 170]],
              [[130, 130, 130, 130, 130, 130], [140, 140, 140, 140, 140, 140], [160, 160, 160, 160, 160, 160], [150, 150, 150, 150, 150, 150], [170, 170, 170, 170, 170, 170]]])


# d(i,r,c,t): Demand 

mean = np.array([[[[100, 100, 100, 100, 100], [120, 120, 120, 120, 120], [110, 110, 100, 110, 110], [130, 130, 130, 130, 130], [140, 140, 140, 140, 140], [125, 125, 125, 125, 125]],
                  [[150, 150, 150, 150, 150], [160, 160, 160, 160, 160], [140, 140, 140, 140, 140], [180, 180, 180, 180, 180], [170, 170, 170, 170, 170], [165, 165, 165, 165, 165]],
                  [[200, 200, 200, 200, 200], [180, 180, 180, 180, 180], [190, 190, 190, 190, 190], [210, 210, 210, 210, 210], [195, 195, 195, 195, 195], [200, 200, 200, 200, 200]],
                  [[170, 170, 170, 170, 170], [140, 140, 140, 140, 140], [160, 160, 160, 160, 160], [150, 150, 150, 150, 150], [180, 180, 180, 180, 180], [190, 190, 190, 190, 190]],
                  [[120, 120, 120, 120, 120], [155, 155, 155, 155, 155], [180, 180, 180, 180, 180], [130, 130, 130, 130, 130], [140, 140, 140, 140, 140], [170, 170, 170, 170, 170]]],
                
                 [[[100, 100, 100, 100, 100], [120, 120, 120, 120, 120], [110, 110, 100, 110, 110], [130, 130, 130, 130, 130], [140, 140, 140, 140, 140], [125, 125, 125, 125, 125]],
                  [[150, 150, 150, 150, 150], [160, 160, 160, 160, 160], [140, 140, 140, 140, 140], [180, 180, 180, 180, 180], [170, 170, 170, 170, 170], [165, 165, 165, 165, 165]],
                  [[200, 200, 200, 200, 200], [180, 180, 180, 180, 180], [190, 190, 190, 190, 190], [210, 210, 210, 210, 210], [195, 195, 195, 195, 195], [200, 200, 200, 200, 200]],
                  [[170, 170, 170, 170, 170], [140, 140, 140, 140, 140], [160, 160, 160, 160, 160], [150, 150, 150, 150, 150], [180, 180, 180, 180, 180], [190, 190, 190, 190, 190]],
                  [[120, 120, 120, 120, 120], [155, 155, 155, 155, 155], [180, 180, 180, 180, 180], [130, 130, 130, 130, 130], [140, 140, 140, 140, 140], [170, 170, 170, 170, 170]]],
                    
                 [[[100, 100, 100, 100, 100], [120, 120, 120, 120, 120], [110, 110, 100, 110, 110], [130, 130, 130, 130, 130], [140, 140, 140, 140, 140], [125, 125, 125, 125, 125]],
                  [[150, 150, 150, 150, 150], [160, 160, 160, 160, 160], [140, 140, 140, 140, 140], [180, 180, 180, 180, 180], [170, 170, 170, 170, 170], [165, 165, 165, 165, 165]],
                  [[200, 200, 200, 200, 200], [180, 180, 180, 180, 180], [190, 190, 190, 190, 190], [210, 210, 210, 210, 210], [195, 195, 195, 195, 195], [200, 200, 200, 200, 200]],
                  [[170, 170, 170, 170, 170], [140, 140, 140, 140, 140], [160, 160, 160, 160, 160], [150, 150, 150, 150, 150], [180, 180, 180, 180, 180], [190, 190, 190, 190, 190]],
                  [[120, 120, 120, 120, 120], [155, 155, 155, 155, 155], [180, 180, 180, 180, 180], [130, 130, 130, 130, 130], [140, 140, 140, 140, 140], [170, 170, 170, 170, 170]]]])



std  = np.array([[[[20, 20, 20, 20, 20], [22, 22, 22, 22, 22], [18, 18, 18, 18, 18], [21, 21, 21, 21, 21], [19, 19, 19, 19, 19], [23, 23, 23, 23, 23]],
                  [[25, 25, 25, 25, 25], [28, 28, 28, 28, 28], [20, 20, 20, 20, 20], [23, 23, 23, 23, 23], [22, 22, 22, 22, 22], [24, 24, 24, 24, 24]],
                  [[30, 30, 30, 30, 30], [35, 35, 35, 35, 35], [32, 32, 32, 32, 32], [29, 29, 29, 29, 29], [28, 28, 28, 28, 28], [21, 21, 21, 21, 21]],
                  [[27, 27, 27, 27, 27], [30, 30, 30, 30, 30], [23, 23, 23, 23, 23], [30, 30, 30, 30, 30], [25, 25, 25, 25, 25], [28, 28, 28, 28, 28]],
                  [[32, 32, 32, 32, 32], [25, 25, 25, 25, 25], [29, 29, 29, 29, 29], [22, 22, 22, 22, 22], [26, 26, 26, 26, 26], [31, 31, 31, 31, 31]]],
                
                 [[[20, 20, 20, 20, 20], [22, 22, 22, 22, 22], [18, 18, 18, 18, 18], [21, 21, 21, 21, 21], [19, 19, 19, 19, 19], [23, 23, 23, 23, 23]],
                  [[25, 25, 25, 25, 25], [28, 28, 28, 28, 28], [20, 20, 20, 20, 20], [23, 23, 23, 23, 23], [22, 22, 22, 22, 22], [24, 24, 24, 24, 24]],
                  [[30, 30, 30, 30, 30], [35, 35, 35, 35, 35], [32, 32, 32, 32, 32], [29, 29, 29, 29, 29], [28, 28, 28, 28, 28], [21, 21, 21, 21, 21]],
                  [[27, 27, 27, 27, 27], [30, 30, 30, 30, 30], [23, 23, 23, 23, 23], [30, 30, 30, 30, 30], [25, 25, 25, 25, 25], [28, 28, 28, 28, 28]],
                  [[32, 32, 32, 32, 32], [25, 25, 25, 25, 25], [29, 29, 29, 29, 29], [22, 22, 22, 22, 22], [26, 26, 26, 26, 26], [31, 31, 31, 31, 31]]],
                    
                 [[[20, 20, 20, 20, 20], [22, 22, 22, 22, 22], [18, 18, 18, 18, 18], [21, 21, 21, 21, 21], [19, 19, 19, 19, 19], [23, 23, 23, 23, 23]],
                  [[25, 25, 25, 25, 25], [28, 28, 28, 28, 28], [20, 20, 20, 20, 20], [23, 23, 23, 23, 23], [22, 22, 22, 22, 22], [24, 24, 24, 24, 24]],
                  [[30, 30, 30, 30, 30], [35, 35, 35, 35, 35], [32, 32, 32, 32, 32], [29, 29, 29, 29, 29], [28, 28, 28, 28, 28], [21, 21, 21, 21, 21]],
                  [[27, 27, 27, 27, 27], [30, 30, 30, 30, 30], [23, 23, 23, 23, 23], [30, 30, 30, 30, 30], [25, 25, 25, 25, 25], [28, 28, 28, 28, 28]],
                  [[32, 32, 32, 32, 32], [25, 25, 25, 25, 25], [29, 29, 29, 29, 29], [22, 22, 22, 22, 22], [26, 26, 26, 26, 26], [31, 31, 31, 31, 31]]]])


np.random.seed(42) 

# Generate demand using broadcasting
demand = np.maximum(0, np.random.normal(mean, std)).astype(int)

print("Generated Demand:")
print(demand)


# Initial inventory
shape_1s = (n_products, n_sites, n_periods)
shape_1r = (n_products, n_retailers, n_periods)

IIP = np.zeros(shape_1s)
IIR = np.zeros(shape_1r)

IIP[:, :, 0] = 100
IIR[:, :, 0] = 100

# Bounds 
min_P, max_P = 75, 400
min_Q, max_Q = 10, 150
min_SP, max_SP = 10, 500

min_IR, max_IR = 10, 3000
min_IP, max_IP = 30, 2000

# Z value Function

def Z_value(SP):
    return (SP-mean)/std

# Inventory - Manufacturer

def inventory_manufacturer(P, Q):
    # Initialize the inventory array
    IP = np.zeros((n_products, n_sites, n_periods), dtype=int)
    
    # Calculate the sum of Q over the retailer axis
    Q_sum = np.sum(Q, axis=2)
    
    # For t == 0
    IP[:, :, 0] = IIP[:, :, 0] + P[:, :, 0] - Q_sum[:, :, 0]
    
    # For t > 0
    for t in range(1, n_periods):
        IP[:, :, t] = IP[:, :, t-1] + P[:, :, t] - Q_sum[:, :, t]
    
    # Clip IP values to the range [min_IP, max_IP]
    IP = np.clip(IP, min_IP, max_IP)
    
    return IP

# Inventory - Retailer

def inventory_retailer(Q, SP):
    # Initialize the inventory array
    IR = np.zeros((n_products, n_retailers, n_periods), dtype=int)
    
    # Calculate the sum of Q over the supplier axis
    Q_sum = np.sum(Q, axis=1)
    
    # Calculate the sum of demand and SP over the customer axis
    demand_sum = np.sum(demand, axis=2)
    SP_sum = np.sum(SP, axis=2)
    
    # Calculate the minimum of demand_sum and SP_sum
    min_demand_SP = np.minimum(demand_sum, SP_sum)
    
    # For t == 0
    IR[:, :, 0] = IIR[:, :, 0] + Q_sum[:, :, 0] - min_demand_SP[:, :, 0]
    
    # For t > 0
    for t in range(1, n_periods):
        IR[:, :, t] = IR[:, :, t-1] + Q_sum[:, :, t] - min_demand_SP[:, :, t]
    
    # Clip IR values to the range [min_IR, max_IR]
    IR = np.clip(IR, min_IR, max_IR)
    
    return IR

# Lower Constraints

def constraints_lower(P, Q, SP):
    IP = inventory_manufacturer(P, Q)
    IR = inventory_retailer(Q, SP)
    
    # Inventory holding capacity for retailers 
    constraint7 = np.all(np.sum(IR, axis=0) <= IRM)

    
    # Product availability at retailers
    # ∑c SP(i,r,c,t) <= ∑s Q(i,s,r,t) + IR(i,r,t-1)
    
    SP_sum = np.sum(SP, axis=2)
    # Calculate the sum of Q over suppliers axis
    Q_sum = np.sum(Q, axis=1)
    # For t == 0
    constraint11_t0 = np.all(SP_sum[:, :, 0] <= Q_sum[:, :, 0] + IIR[:, :, 0])
    # For t > 0
    constraint11_t_gt_0 = np.all(SP_sum[:, :, 1:] <= Q_sum[:, :, 1:] + IR[:, :, :-1])
    # Combine both conditions
    constraint11 = constraint11_t0 and constraint11_t_gt_0

    
    SP_check = np.all((SP >= min_SP) & (SP <= max_SP))
    Q_check  = np.all((Q >= min_Q) & (Q <= max_Q))
    IR_check = np.all((IR >= min_IR) & (IR <= max_IR))
    
    constraint12 = SP_check and Q_check and IR_check

    constraint13 = np.all(SP <= demand)

    constraint6 = np.all(np.sum(Q, axis=2) <= (P + IP))

    constraints = [constraint7, constraint11, constraint12, constraint13, constraint6]
    return all(constraints)

# Upper Constraints

def constraints_upper(P, Q, SP):
    IP = inventory_manufacturer(P, Q)
    
    # Constraints
    constraint1 = np.all(P <= CAP) 
    
    constraint3 = np.all(np.sum(IP, axis=0) <= IPM) 
            
    # Production Availability
    # Q(i,s,r,t) - IP(i,s,t-1) <= P(i,s,t)

    Q_sum = np.sum(Q, axis=2)
    constraint4_t0 = np.all(Q_sum[:, :, 0] - IIP[:, :, 0] <= P[:, :, 0])
    # For t > 0
    constraint4_t_gt_0 = np.all(Q_sum[:, :, 1:] - IP[:, :, :-1] <= P[:, :, 1:])
    # Combine both conditions
    constraint4 = constraint4_t0 and constraint4_t_gt_0
        
    P_check = np.all((P >= min_P) & (P <= max_P))
    IP_check = np.all((IP >= min_IP) & (IP <= max_IP))
    constraint5 = P_check and IP_check

    constraints = [constraint1, constraint3, constraint4, constraint5]
    return all(constraints)


# Lower Level - Objective Function

def objective_function_lower(P, Q, SP):
    IR = inventory_retailer(Q, SP)
    
    # Z value 
    Z = Z_value(SP)
    
    
    # Unit selling price from retailers to end customers RE!  
    # o : i,r,c
    RE_cost = 0
    for i in I:
        for r in R:
            for t in T:
                mean_sum = np.sum(mean, axis=3)
                std_sum = np.sum(std, axis=3)
                Z_sum = np.sum(Z, axis=3)
                expected_RE = o * (mean_sum + std_sum * (-norm.pdf(Z_sum) + (1 - norm.cdf(Z_sum)) * Z_sum))
                # toplam RE
                RE_cost = np.sum(expected_RE)
                
                
    # hr is 2dimensional array 
    # Expected Inventory Holding Cost
    IC_cost = 0
    for i in I:
        for r in R:
            for t in T:
                expected_IC = hr * np.sum(IR, axis=2)
                IC_cost = np.sum(expected_IC)
                                        
    # Expected Customer Shortage Cost 
    UP_cost = 0
    for i in I:
        for r in R:
            for t in T:
                # Calculate the sum of standard deviations across all C
                std_sum = np.sum(std, axis=3)
                Z_sum = np.sum(Z, axis=3)
                # IS: i,r,c
                expected_UP = std_sum * (-norm.pdf(Z_sum) + (1 - norm.cdf(Z_sum)) * Z_sum)
                UP_cost = np.sum(-1*IS*expected_UP)           

    # Unit selling cost of product i from plant s to retailer r in period t
    # w(i,s,r) * Q(i,s,r,t)
    w_cost = 0
    for i in I:
        for s in S:
            for r in R:
                w_selling = w * np.sum(Q, axis=3)
                w_cost = np.sum(w_selling)
               
    
    # Transportation cost from retailer to end customer ts: i,r,c
    transportation_cost = 0
    for i in I:
        for r in R:
            for c in C:
                transportation = ts * np.sum(SP, axis=3)
                transportation_cost = np.sum(transportation)
    

    objective_function_lower = RE_cost - (IC_cost + UP_cost + w_cost + transportation_cost)
    return objective_function_lower, RE_cost, IC_cost, UP_cost, w_cost, transportation_cost


# Upper Level - Objective Function

def objective_function_upper(P, Q):
    IP = inventory_manufacturer(P, Q)
    
    # Unit selling cost of product i from plant s to retailer r in period t
    # w(i,s,r) * Q(i,s,r,t)
    w_cost = 0
    for i in I:
        for s in S:
            for r in R:
                w_selling = w * np.sum(Q, axis=3)
                w_cost = np.sum(w_selling)


    # Production Cost
    production_cost = 0  
    for i in I:
        for s in S:
            p_cost = (FC + PC) * np.sum(P, axis=2)
            production_cost = np.sum(p_cost)

    # Transportation Cost
    transportation_cost = 0
    for i in I:
        for s in S:
            for r in R:
                t_cost = tc * np.sum(Q, axis=3)
                transportation_cost = np.sum(t_cost)


    holding_cost = 0
    for i in I:
        for s in S:
            h_cost = hp * np.sum(IP, axis=2)
            holding_cost = np.sum(h_cost)

    objective_function_upper = w_cost - (production_cost + transportation_cost + holding_cost)
    return objective_function_upper, w_cost, production_cost, transportation_cost, holding_cost

# GENETIC ALGORITHM

def initialize_population(pop_size):
    population = []
    for _ in range(pop_size):
        P = np.random.uniform(min_P, max_P, size=(n_products, n_sites, n_periods)).astype(int)
        Q = np.random.uniform(min_Q, max_Q, size=(n_products, n_sites, n_retailers, n_periods)).astype(int)
        SP = np.random.uniform(min_SP, max_SP, size=(n_products, n_retailers, n_customers, n_periods)).astype(int)
        
        
        # Clip the values to ensure they stay within the bounds
        P = np.clip(P, min_P, max_P)
        Q = np.clip(Q, min_Q, max_Q)
        SP = np.clip(SP, min_SP, max_SP)
        
        individual = {'P': P, 'Q': Q, 'SP': SP}
        individual['lower_fitness'] = objective_function_lower(P, Q, SP)[0]
        individual['upper_fitness'] = objective_function_upper(P, Q)[0]
        
        population.append(individual)
    return population


def crossover(parent1, parent2):
    crossover_point = random.randint(1, n_periods - 1)
    child1 = {'P': np.concatenate((parent1['P'][:, :, :crossover_point], parent2['P'][:, :, crossover_point:]), axis=2),
              'Q': np.concatenate((parent1['Q'][:, :, :, :crossover_point], parent2['Q'][:, :, :, crossover_point:]), axis=3),
              'SP': np.concatenate((parent1['SP'][:, :, :, :crossover_point], parent2['SP'][:, :, :, crossover_point:]), axis=3)}
    child2 = {'P': np.concatenate((parent2['P'][:, :, :crossover_point], parent1['P'][:, :, crossover_point:]), axis=2),
              'Q': np.concatenate((parent2['Q'][:, :, :, :crossover_point], parent1['Q'][:, :, :, crossover_point:]), axis=3),
              'SP': np.concatenate((parent2['SP'][:, :, :, :crossover_point], parent1['SP'][:, :, :, crossover_point:]), axis=3)}
    return child1, child2

def mutate(individual, mutation_rate):
    mutation_mask_P = np.random.rand(*individual['P'].shape) < mutation_rate
    random_values_P = np.random.uniform(min_P, max_P, size=individual['P'].shape).astype(int) + np.random.uniform(0, 10, size=individual['P'].shape).astype(int)
    individual['P'][mutation_mask_P] = random_values_P[mutation_mask_P]
    individual['P'] = np.clip(individual['P'], min_P, max_P)  # Clip P values

    mutation_mask_Q = np.random.rand(*individual['Q'].shape) < mutation_rate
    random_values_Q = np.random.uniform(min_Q, max_Q, size=individual['Q'].shape).astype(int) + np.random.uniform(0, 10, size=individual['Q'].shape).astype(int)
    individual['Q'][mutation_mask_Q] = random_values_Q[mutation_mask_Q]
    individual['Q'] = np.clip(individual['Q'], min_Q, max_Q)  # Clip Q values

    mutation_mask_SP = np.random.rand(*individual['SP'].shape) < mutation_rate
    random_values_SP = np.random.uniform(min_SP, max_SP, size=individual['SP'].shape).astype(int) + np.random.uniform(0, 10, size=individual['SP'].shape).astype(int)
    individual['SP'][mutation_mask_SP] = random_values_SP[mutation_mask_SP]
    individual['SP'] = np.clip(individual['SP'], min_SP, max_SP)  # Clip SP values

    return individual



def tournament_selection(population, tournament_size=3):
    tournament = random.sample(population, tournament_size)
    best_individual = max(tournament, key=lambda ind: ind['upper_fitness'] if constraints_upper(ind['P'], ind['Q'], ind['SP']) else float('-inf'))
    return best_individual


def select_parents(population, tournament_size=3):
    parent1 = tournament_selection(population, tournament_size)
    parent2 = tournament_selection(population, tournament_size)
    return parent1, parent2

def optimize_inner(P, Q, pop_size):
    best_RE = None
    best_IC = None
    best_CS = None
    best_W = None
    best_SHIPPING_L = None
    
    best_SP = None
    best_fitness = float('-inf')
    for _ in range(pop_size): 
        SP = np.random.uniform(min_SP, max_SP, size=(n_products, n_retailers, n_customers, n_periods)).astype(int)
        if constraints_lower(P, Q, SP):
            fitness, RE, IC, CS, W, SHIPPING_L = objective_function_lower(P, Q, SP)
            if fitness > best_fitness:
                best_fitness = fitness
                best_SP = SP
                
                best_RE = RE
                best_IC = IC
                best_CS = CS
                best_W = W
                best_SHIPPING_L = SHIPPING_L
                
    return best_SP, best_fitness, best_RE, best_IC, best_CS, best_W, best_SHIPPING_L


def genetic_algorithm(pop_size, generations, crossover_rate=0.7, mutation_rate=0.70):
    population = initialize_population(pop_size)
    global_best = max(population, key=lambda ind: ind['upper_fitness'] if constraints_upper(ind['P'], ind['Q'], ind['SP']) else float('-inf'))
    best_fitness_per_generation_upper = []
    best_fitness_per_generation_lower = []

    # Initialize variables to store the best costs
    RE = IC = CS = W_L = SHIPPING_L = W_U = P_ = SHIPPING_U = HOLDING = 0

    for generation in range(generations):
        new_population = []

        # Selection, Crossover, and Mutation
        for _ in range(pop_size // 2):
            parent1, parent2 = select_parents(population)
            if random.random() < crossover_rate:
                child1, child2 = crossover(parent1, parent2)
            else:
                child1, child2 = parent1.copy(), parent2.copy()
            
            child1 = mutate(child1, mutation_rate)
            child2 = mutate(child2, mutation_rate)
            
            for child in [child1, child2]:
                P, Q, SP = child['P'], child['Q'], child['SP']
                best_SP, lower_fitness, best_RE, best_IC, best_CS, best_W, best_SHIPPING_L = optimize_inner(P, Q, pop_size)
                if best_SP is not None and constraints_upper(P, Q, best_SP):
                    child['SP'] = best_SP
                    child['lower_fitness'] = lower_fitness
                    child['upper_fitness'] = objective_function_upper(P, Q)[0]
                    
            child1['lower_fitness'] = objective_function_lower(child1['P'], child1['Q'], child1['SP'])[0]
            child1['upper_fitness'] = objective_function_upper(child1['P'], child1['Q'])[0]
            child2['lower_fitness'] = objective_function_lower(child2['P'], child2['Q'], child2['SP'])[0]
            child2['upper_fitness'] = objective_function_upper(child2['P'], child2['Q'])[0]
            
            new_population.extend([child1, child2])
            
        population = new_population
        
        # Update global best after creating new population
        for individual in new_population:
            if individual['upper_fitness'] > global_best['upper_fitness'] and individual['lower_fitness'] > global_best['lower_fitness']:
                global_best = individual.copy()
        
        population = new_population
        
        # Calculate costs for the best individual
        RE = objective_function_lower(global_best['P'], global_best['Q'], global_best['SP'])[1]
        IC = objective_function_lower(global_best['P'], global_best['Q'], global_best['SP'])[2]
        CS = objective_function_lower(global_best['P'], global_best['Q'], global_best['SP'])[3]
        W_L = objective_function_lower(global_best['P'], global_best['Q'], global_best['SP'])[4]
        SHIPPING_L = objective_function_lower(global_best['P'], global_best['Q'], global_best['SP'])[5]
                
        W_U = objective_function_upper(global_best['P'], global_best['Q'])[1]
        P_ = objective_function_upper(global_best['P'], global_best['Q'])[2]
        SHIPPING_U = objective_function_upper(global_best['P'], global_best['Q'])[3]
        HOLDING = objective_function_upper(global_best['P'], global_best['Q'])[4]
        
        best_fitness_per_generation_upper.append(global_best['upper_fitness'])
        best_fitness_per_generation_lower.append(global_best['lower_fitness'])
        
        print(f"Generation {generation + 1}: Global Best Upper = {global_best['upper_fitness']}, Global Best Lower = {global_best['lower_fitness']}")
        print(f"Generation {generation + 1}: RE Cost = {RE}, IC Cost = {IC}, CS Cost = {CS}, W Cost for Retailers = {W_L}, Shipping Cost for Retailers = {SHIPPING_L}")
        print(f"Generation {generation + 1}: W Cost for Plants = {W_U}, Production Cost = {P_}, Shipping Cost for Plants = {SHIPPING_U}, Holding Cost for Plants = {HOLDING}")
        
    return (global_best['P'], global_best['Q'], global_best['SP'], global_best['upper_fitness'], 
            global_best['lower_fitness'], best_fitness_per_generation_upper, best_fitness_per_generation_lower, 
            RE, IC, CS, W_L, SHIPPING_L, W_U, P_, SHIPPING_U, HOLDING)


# PARTICLE SWARM OPTIMIZATION

def optimize_innerPSO(P, Q, pop_size):
    best_SP = None
    best_RE = None
    best_IC = None
    best_CS = None
    best_W = None
    best_SHIPPING_L = None
    best_fitness = float('-inf')
    for _ in range(pop_size): 
        SP = np.random.uniform(min_SP, max_SP, size=(n_products, n_retailers, n_customers, n_periods)).astype(int)
        if constraints_lower(P, Q, SP):
            fitness, RE, IC, CS, W, SHIPPING_L = objective_function_lower(P, Q, SP)
            if fitness > best_fitness:
                best_fitness = fitness
                best_SP = SP
                best_RE = RE
                best_IC = IC
                best_CS = CS
                best_W = W
                best_SHIPPING_L = SHIPPING_L
    return best_SP, best_fitness, best_RE, best_IC, best_CS, best_W, best_SHIPPING_L

def initialize_populationPSO(pop_size):
    population = []
    for _ in range(pop_size):
        P = np.random.uniform(min_P, max_P, size=(n_products, n_sites, n_periods)).astype(int)
        Q = np.random.uniform(min_Q, max_Q, size=(n_products, n_sites, n_retailers, n_periods)).astype(int)
        SP = np.random.uniform(min_SP, max_SP, size=(n_products, n_retailers, n_customers, n_periods)).astype(int)
        
        individual = {'P': P, 'Q': Q, 'SP': SP}
        individual['lower_fitness'] = objective_function_lower(P, Q, SP)[0]
        individual['upper_fitness'] = objective_function_upper(P, Q)[0]
        population.append(individual)
    return population

def update_velocity(position, velocity, best_position, current_best_position, inertia_weight, cognitive_weight, social_weight):
    r1, r2 = np.random.rand(*position.shape), np.random.rand(*position.shape)
    cognitive_component = cognitive_weight * r1 * (best_position - position)
    social_component = social_weight * r2 * (current_best_position - position)
    new_velocity = inertia_weight * velocity + cognitive_component + social_component
    return new_velocity

def update_position(position, velocity, min_val, max_val):
    new_position = position + velocity
    new_position = np.clip(new_position, min_val, max_val)  
    return new_position


def pso(pop_size, generations, inertia_weight=0.7, cognitive_weight=1.5, social_weight=2):
    population = initialize_populationPSO(pop_size)
    global_best = max(population, key=lambda ind: ind['upper_fitness'] if constraints_upper(ind['P'], ind['Q'], ind['SP']) else float('-inf'))
    
    # Initialize velocities
    velocities_P = np.random.uniform(0, 10, size=(pop_size, n_products, n_sites, n_periods)).astype(int)
    velocities_Q = np.random.uniform(0, 10, size=(pop_size, n_products, n_sites, n_retailers, n_periods)).astype(int)
    velocities_SP = np.random.uniform(0, 10, size=(pop_size, n_products, n_retailers, n_customers, n_periods)).astype(int)
    
    best_positions_P = np.array([ind['P'] for ind in population])
    best_positions_Q = np.array([ind['Q'] for ind in population])
    best_positions_SP = np.array([ind['SP'] for ind in population])

    best_fitness_per_generation_upper = []
    best_fitness_per_generation_lower = []
    for generation in range(generations):
        for i, individual in enumerate(population):
            P, Q, SP = individual['P'], individual['Q'], individual['SP']
            
            # Optimize the inner problem for the current particle
            best_SP, lower_fitness, best_RE, best_IC, best_CS, best_W, best_SHIPPING_L = optimize_innerPSO(P, Q, pop_size)
            if best_SP is not None and constraints_upper(P, Q, best_SP):
                individual['SP'] = best_SP
                individual['lower_fitness'] = lower_fitness
                individual['upper_fitness'] = objective_function_upper(P, Q)[0]
                
            # Update velocities and positions for each dimension
            velocities_P[i] = update_velocity(P, velocities_P[i], best_positions_P[i], global_best['P'], inertia_weight, cognitive_weight, social_weight)
            velocities_Q[i] = update_velocity(Q, velocities_Q[i], best_positions_Q[i], global_best['Q'], inertia_weight, cognitive_weight, social_weight)
            velocities_SP[i] = update_velocity(SP, velocities_SP[i], best_positions_SP[i], global_best['SP'], inertia_weight, cognitive_weight, social_weight)
            
            new_P = update_position(P, velocities_P[i], min_P, max_P)
            new_Q = update_position(Q, velocities_Q[i], min_Q, max_Q)
            new_SP = update_position(SP, velocities_SP[i], min_SP, max_SP)
            
            # Evaluate new positions
            new_individual = {'P': new_P, 'Q': new_Q, 'SP': new_SP}
            new_individual['lower_fitness'] = objective_function_lower(new_individual['P'], new_individual['Q'], new_individual['SP'])[0]
            new_individual['upper_fitness'] = objective_function_upper(new_individual['P'], new_individual['Q'])[0]
            
            # Update personal best if the new position is better
            if new_individual['upper_fitness'] > individual['upper_fitness']:
                best_positions_P[i] = new_P
                best_positions_Q[i] = new_Q
                best_positions_SP[i] = new_SP
                individual['P'] = new_P
                individual['Q'] = new_Q
                individual['SP'] = new_SP
                individual['upper_fitness'] = new_individual['upper_fitness']
                individual['lower_fitness'] = new_individual['lower_fitness']
            
            # Update global best if the new position is better
            if new_individual['upper_fitness'] > global_best['upper_fitness'] and new_individual['lower_fitness'] > global_best['lower_fitness']:
                global_best = new_individual
        
        # Store fitness values for analysis
        best_fitness_per_generation_upper.append(global_best['upper_fitness'])
        best_fitness_per_generation_lower.append(global_best['lower_fitness'])
        
        # Print generation statistics
        RE = objective_function_lower(global_best['P'], global_best['Q'], global_best['SP'])[1]
        IC = objective_function_lower(global_best['P'], global_best['Q'], global_best['SP'])[2]
        CS = objective_function_lower(global_best['P'], global_best['Q'], global_best['SP'])[3]
        W_L = objective_function_lower(global_best['P'], global_best['Q'], global_best['SP'])[4]
        SHIPPING_L = objective_function_lower(global_best['P'], global_best['Q'], global_best['SP'])[5]
        W_U = objective_function_upper(global_best['P'], global_best['Q'])[1]
        P = objective_function_upper(global_best['P'], global_best['Q'])[2]
        SHIPPING_U = objective_function_upper(global_best['P'], global_best['Q'])[3]
        HOLDING = objective_function_upper(global_best['P'], global_best['Q'])[4]
        
        print(f"Generation {generation+1}: Global Best Upper = {global_best['upper_fitness']}, Global Best Lower = {global_best['lower_fitness']}") 
        print(f"Generation {generation+1}: RE Cost = {RE}, IC Cost = {IC}, CS Cost = {CS}, W Cost for Retailers = {W_L}, Shipping Cost for Retailers = {SHIPPING_L}")
        print(f"Generation {generation+1}: W Cost for Plants = {W_U}, P Cost = {P}, Shipping Cost for Plants = {SHIPPING_U}, Holding Cost for Plants = {HOLDING}")
    
    return global_best['P'], global_best['Q'], global_best['SP'], global_best['upper_fitness'], global_best['lower_fitness'], best_fitness_per_generation_upper, best_fitness_per_generation_lower, RE, IC, CS, W_L, SHIPPING_L, W_U, P, SHIPPING_U, HOLDING

# RESULTS OF EACH EXPERIMENT

# POP_SIZE = 15, GENERATIONS = 50
# GA 1
pop_size = 15
generations = 50

if pop_size and generations:
    # Run the genetic algorithm
    GA_P, GA_Q, GA_SP, GA_best_upper_fitness, GA_best_lower_fitness, GA_best_fitness_per_generation_upper, GA_best_fitness_per_generation_lower, RE, IC, CS, W_L, SHIPPING_L, W_U, P_Cost, SHIPPING_U, HOLDING = genetic_algorithm(pop_size, generations)
    
    # Print the best solutions and costs
    print(f'Best solution P: {GA_P}, Best solution Q: {GA_Q}, Best solution SP: {GA_SP}, Outer Fitness: {GA_best_upper_fitness}, Inner Fitness: {GA_best_lower_fitness}')
    print(f'RE Cost: {RE}, IC Cost: {IC}, CS Cost: {CS}, W_L Cost: {W_L}, SHIPPING_L Cost: {SHIPPING_L}, W_U Cost: {W_U}, P Cost: {P_Cost}, SHIPPING_U Cost: {SHIPPING_U}, HOLDING Cost: {HOLDING}')

    # Calculate and print the best inventory solutions
    GA_IP = inventory_manufacturer(GA_P, GA_Q)
    print('Best Solution IP:', GA_IP)

    GA_IR = inventory_retailer(GA_Q, GA_SP)
    print('Best Solution IR:', GA_IR)

    # Plotting the fitness over generations
    plt.plot(range(1, generations + 1), GA_best_fitness_per_generation_upper)
    plt.xlabel('Generation')
    plt.ylabel('Best Upper Fitness')
    plt.title('Best Upper Fitness Over Generations')
    plt.show()

    plt.plot(range(1, generations + 1), GA_best_fitness_per_generation_lower)
    plt.xlabel('Generation')
    plt.ylabel('Best Lower Fitness')
    plt.title('Best Lower Fitness Over Generations')
    plt.show()
    
# PSO 1

if pop_size and generations:
    # Run the PSO algorithm
    PSO_P, PSO_Q, PSO_SP, PSO_best_upper_fitness, PSO_best_lower_fitness, PSO_best_fitness_per_generation_upper, PSO_best_fitness_per_generation_lower, RE, IC, CS, W_L, SHIPPING_L, W_U, P, SHIPPING_U, HOLDING = pso(pop_size, generations)

    # Print the best solutions and costs
    print(f'Best solution P: {PSO_P}')
    print(f'Best solution Q: {PSO_Q}')
    print(f'Best solution SP: {PSO_SP}')
    print(f'Outer Fitness: {PSO_best_upper_fitness}')
    print(f'Inner Fitness: {PSO_best_lower_fitness}')

    print(f'RE Cost: {RE}')
    print(f'IC Cost: {IC}')
    print(f'CS Cost: {CS}')
    print(f'W_L Cost: {W_L}')
    print(f'SHIPPING_L Cost: {SHIPPING_L}')

    print(f'W_U Cost: {W_U}')
    print(f'P Cost: {P}')
    print(f'SHIPPING_U Cost: {SHIPPING_U}')
    print(f'HOLDING Cost: {HOLDING}')

    # Calculate and print the best inventory solutions
    PSO_IP = inventory_manufacturer(PSO_P, PSO_Q)
    print('Best Solution IP:', PSO_IP)

    PSO_IR = inventory_retailer(PSO_Q, PSO_SP)
    print('Best Solution IR:', PSO_IR)

    # Plotting the fitness over generations
    plt.plot(range(1, generations + 1), PSO_best_fitness_per_generation_upper)
    plt.xlabel('Generation')
    plt.ylabel('Best Upper Fitness')
    plt.title('Best Upper Fitness Over Generations')
    plt.show()

    plt.plot(range(1, generations + 1), PSO_best_fitness_per_generation_lower)
    plt.xlabel('Generation')
    plt.ylabel('Best Lower Fitness')
    plt.title('Best Lower Fitness Over Generations')
    plt.show()

# PLOT 1
# Function to create plots
def plot_fitness1(generations, GA_data, PSO_data, ylabel, title, label_GA='GA', label_PSO='PSO'):
    # Create a figure with a transparent background
    fig = plt.figure()
    fig.patch.set_facecolor('#8adcff')  # Figure background color
    fig.patch.set_alpha(0.3)            # Transparency

    plt.rcParams['font.family'] = ['Times New Roman']
    plt.rcParams['font.serif'] = ['Times New Roman']

    # Create an axis with a background
    ax = fig.add_subplot(111)
    ax.set_facecolor('#c8fafa')         # Axes background color
    ax.patch.set_alpha(1)               # Transparency

    # Plot GA data if provided
    if GA_data is not None:
        plt.plot(range(1, generations + 1), GA_data, color='#fc03ad', linestyle='-', linewidth=2, marker='o', markersize=2, label=label_GA)
    
    # Plot PSO data if provided
    if PSO_data is not None:
        plt.plot(range(1, generations + 1), PSO_data, color='#6f369e', linestyle='-', linewidth=2, marker='s', markersize=2, label=label_PSO)

    # Set labels and title
    ax.set_xlabel('Generation', fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    ax.set_title(title, fontsize=16)

    # Adding a legend
    plt.legend()

    # Display the plot
    plt.show()

# Usage:
plot_fitness1(generations, GA_best_fitness_per_generation_upper, PSO_best_fitness_per_generation_upper, 'Best Upper Fitness', 'Best Upper Fitness Over Generations')
plot_fitness1(generations, GA_best_fitness_per_generation_upper, None, 'Best Upper Fitness', 'GA Best Upper Fitness Over Generations')
plot_fitness1(generations, None, PSO_best_fitness_per_generation_upper, 'Best Upper Fitness', 'PSO Best Upper Fitness Over Generations')
plot_fitness1(generations, GA_best_fitness_per_generation_lower, PSO_best_fitness_per_generation_lower, 'Best Lower Fitness', 'Best Lower Fitness Over Generations')
plot_fitness1(generations, GA_best_fitness_per_generation_lower, None, 'Best Lower Fitness', 'GA Best Lower Fitness Over Generations')
plot_fitness1(generations, None, PSO_best_fitness_per_generation_lower, 'Best Lower Fitness', 'PSO Best Lower Fitness Over Generations')


# POP_SIZE = 15, GENERATIONS = 150
# GA 2
pop_size2 = 15
generations2 = 150

if pop_size2 and generations2:
    # Run the genetic algorithm
    GA2_P, GA2_Q, GA2_SP, GA2_best_upper_fitness, GA2_best_lower_fitness, GA2_best_fitness_per_generation_upper, GA2_best_fitness_per_generation_lower, RE2G, IC2G, CS2G, W_L2G, SHIPPING_L2G, W_U2G, P_Cost2G, SHIPPING_U2G, HOLDING2G = genetic_algorithm(pop_size2, generations2)
    
    # Print the best solutions and costs
    print(f'Best solution P: {GA2_P}, Best solution Q: {GA2_Q}, Best solution SP: {GA2_SP}, Outer Fitness: {GA2_best_upper_fitness}, Inner Fitness: {GA2_best_lower_fitness}')
    print(f'RE Cost: {RE2G}, IC Cost: {IC2G}, CS Cost: {CS2G}, W_L Cost: {W_L2G}, SHIPPING_L Cost: {SHIPPING_L2G}, W_U Cost: {W_U2G}, P Cost: {P_Cost2G}, SHIPPING_U Cost: {SHIPPING_U2G}, HOLDING Cost: {HOLDING2G}')

    # Calculate and print the best inventory solutions
    GA2_IP = inventory_manufacturer(GA2_P, GA2_Q)
    print('Best Solution IP:', GA2_IP)

    GA2_IR = inventory_retailer(GA2_Q, GA2_SP)
    print('Best Solution IR:', GA2_IR)

    # Plotting the fitness over generations
    plt.plot(range(1, generations2 + 1), GA2_best_fitness_per_generation_upper)
    plt.xlabel('Generation')
    plt.ylabel('Best Upper Fitness')
    plt.title('Best Upper Fitness Over Generations')
    plt.show()

    plt.plot(range(1, generations2 + 1), GA2_best_fitness_per_generation_lower)
    plt.xlabel('Generation')
    plt.ylabel('Best Lower Fitness')
    plt.title('Best Lower Fitness Over Generations')
    plt.show()

# PSO 2

if pop_size2 and generations2:
    # Run the PSO algorithm
    PSO2_P, PSO2_Q, PSO2_SP, PSO2_best_upper_fitness, PSO2_best_lower_fitness, PSO2_best_fitness_per_generation_upper, PSO2_best_fitness_per_generation_lower, RE2PSO, IC2PSO, CS2PSO, W_L2PSO, SHIPPING_L2PSO, W_U2PSO, P2PSO, SHIPPING_U2PSO, HOLDING2PSO = pso(pop_size2, generations2)

    # Print the best solutions and costs
    print(f'Best solution P: {PSO2_P}')
    print(f'Best solution Q: {PSO2_Q}')
    print(f'Best solution SP: {PSO2_SP}')
    print(f'Outer Fitness: {PSO2_best_upper_fitness}')
    print(f'Inner Fitness: {PSO2_best_lower_fitness}')
    
    print(f"RE Cost: {RE2PSO}, IC Cost: {IC2PSO}, CS Cost: {CS2PSO}, W_L Cost: {W_L2PSO}, SHIPPING_L Cost: {SHIPPING_L2PSO}, W_U Cost: {W_U2PSO}, P Cost: {P2PSO}, SHIPPING_U Cost: {SHIPPING_U2PSO}, HOLDING Cost: {HOLDING2PSO}")
    

    # Calculate and print the best inventory solutions
    PSO2_IP = inventory_manufacturer(PSO2_P, PSO2_Q)
    print('Best Solution IP:', PSO2_IP)

    PSO2_IR = inventory_retailer(PSO2_Q, PSO2_SP)
    print('Best Solution IR:', PSO2_IR)

    # Plotting the fitness over generations
    plt.plot(range(1, generations2 + 1), PSO2_best_fitness_per_generation_upper)
    plt.xlabel('Generation')
    plt.ylabel('Best Upper Fitness')
    plt.title('Best Upper Fitness Over Generations')
    plt.show()

    plt.plot(range(1, generations2 + 1), PSO2_best_fitness_per_generation_lower)
    plt.xlabel('Generation')
    plt.ylabel('Best Lower Fitness')
    plt.title('Best Lower Fitness Over Generations')
    plt.show()


# PLOT 2

def plot_fitness2(generations2, GA_data, PSO_data, ylabel, title, label_GA='GA', label_PSO='PSO'):
    # Create a figure with a transparent background
    fig = plt.figure()
    fig.patch.set_facecolor('#8adcff')  # Figure background color
    fig.patch.set_alpha(0.3)            # Transparency

    plt.rcParams['font.family'] = ['Times New Roman']
    plt.rcParams['font.serif'] = ['Times New Roman']

    # Create an axis with a background
    ax = fig.add_subplot(111)
    ax.set_facecolor('#c8fafa')         # Axes background color
    ax.patch.set_alpha(1)               # Transparency

    # Plot GA data if provided
    if GA_data is not None:
        plt.plot(range(1, generations2 + 1), GA_data, color='#fc03ad', linestyle='-', linewidth=2, marker='o', markersize=2, label=label_GA)
    
    # Plot PSO data if provided
    if PSO_data is not None:
        plt.plot(range(1, generations2 + 1), PSO_data, color='#6f369e', linestyle='-', linewidth=2, marker='s', markersize=2, label=label_PSO)

    # Set labels and title
    ax.set_xlabel('Generation', fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    ax.set_title(title, fontsize=16)

    # Adding a legend
    plt.legend()

    # Display the plot
    plt.show()

# Usage:
plot_fitness2(generations2, GA2_best_fitness_per_generation_upper, PSO2_best_fitness_per_generation_upper, 'Best Upper Fitness', 'Best Upper Fitness Over Generations')
plot_fitness2(generations2, GA2_best_fitness_per_generation_upper, None, 'Best Upper Fitness', 'GA Best Upper Fitness Over Generations')
plot_fitness2(generations2, None, PSO2_best_fitness_per_generation_upper, 'Best Upper Fitness', 'PSO Best Upper Fitness Over Generations')
plot_fitness2(generations2, GA2_best_fitness_per_generation_lower, PSO2_best_fitness_per_generation_lower, 'Best Lower Fitness', 'Best Lower Fitness Over Generations')
plot_fitness2(generations2, GA2_best_fitness_per_generation_lower, None, 'Best Lower Fitness', 'GA Best Lower Fitness Over Generations')
plot_fitness2(generations2, None, PSO2_best_fitness_per_generation_lower, 'Best Lower Fitness', 'PSO Best Lower Fitness Over Generations')


# POP_SIZE = 30, GENERATIONS = 50
# GA 3
pop_size3 = 30
generations3 = 50

if pop_size3 and generations3:
    # Run the genetic algorithm
    GA3_P, GA3_Q, GA3_SP, GA3_best_upper_fitness, GA3_best_lower_fitness, GA3_best_fitness_per_generation_upper, GA3_best_fitness_per_generation_lower, RE3G, IC3G, CS3G, W_L3G, SHIPPING_L3G, W_U3G, P_Cost3G, SHIPPING_U3G, HOLDING3G = genetic_algorithm(pop_size3, generations3)
    
    # Print the best solutions and costs
    print(f'Best solution P: {GA3_P}, Best solution Q: {GA3_Q}, Best solution SP: {GA3_SP}, Outer Fitness: {GA3_best_upper_fitness}, Inner Fitness: {GA3_best_lower_fitness}')
    print(f'RE Cost: {RE3G}, IC Cost: {IC3G}, CS Cost: {CS3G}, W_L Cost: {W_L3G}, SHIPPING_L Cost: {SHIPPING_L3G}, W_U Cost: {W_U3G}, P Cost: {P_Cost3G}, SHIPPING_U Cost: {SHIPPING_U3G}, HOLDING Cost: {HOLDING3G}')

    # Calculate and print the best inventory solutions
    GA3_IP = inventory_manufacturer(GA3_P, GA3_Q)
    print('Best Solution IP:', GA3_IP)

    GA3_IR = inventory_retailer(GA3_Q, GA3_SP)
    print('Best Solution IR:', GA3_IR)

    # Plotting the fitness over generations
    plt.plot(range(1, generations3 + 1), GA3_best_fitness_per_generation_upper)
    plt.xlabel('Generation')
    plt.ylabel('Best Upper Fitness')
    plt.title('Best Upper Fitness Over Generations')
    plt.show()

    plt.plot(range(1, generations3 + 1), GA3_best_fitness_per_generation_lower)
    plt.xlabel('Generation')
    plt.ylabel('Best Lower Fitness')
    plt.title('Best Lower Fitness Over Generations')
    plt.show()


# PSO 3
if pop_size3 and generations3:
    # Run the PSO algorithm
    PSO3_P, PSO3_Q, PSO3_SP, PSO3_best_upper_fitness, PSO3_best_lower_fitness, PSO3_best_fitness_per_generation_upper, PSO3_best_fitness_per_generation_lower, RE3PSO, IC3PSO, CS3PSO, W_L3PSO, SHIPPING_L3PSO, W_U3PSO, P3PSO, SHIPPING_U3PSO, HOLDING3PSO = pso(pop_size3, generations3)

    # Print the best solutions and costs
    print(f'Best solution P: {PSO3_P}')
    print(f'Best solution Q: {PSO3_Q}')
    print(f'Best solution SP: {PSO3_SP}')
    print(f'Outer Fitness: {PSO3_best_upper_fitness}')
    print(f'Inner Fitness: {PSO3_best_lower_fitness}')
    
    print(f"RE Cost: {RE3PSO}, IC Cost: {IC3PSO}, CS Cost: {CS3PSO}, W_L Cost: {W_L3PSO}, SHIPPING_L Cost: {SHIPPING_L3PSO}, W_U Cost: {W_U3PSO}, P Cost: {P3PSO}, SHIPPING_U Cost: {SHIPPING_U3PSO}, HOLDING Cost: {HOLDING2PSO}")


    # Calculate and print the best inventory solutions
    PSO3_IP = inventory_manufacturer(PSO3_P, PSO3_Q)
    print('Best Solution IP:', PSO3_IP)

    PSO3_IR = inventory_retailer(PSO3_Q, PSO3_SP)
    print('Best Solution IR:', PSO3_IR)

    # Plotting the fitness over generations
    plt.plot(range(1, generations3 + 1), PSO3_best_fitness_per_generation_upper)
    plt.xlabel('Generation')
    plt.ylabel('Best Upper Fitness')
    plt.title('Best Upper Fitness Over Generations')
    plt.show()

    plt.plot(range(1, generations3 + 1), PSO3_best_fitness_per_generation_lower)
    plt.xlabel('Generation')
    plt.ylabel('Best Lower Fitness')
    plt.title('Best Lower Fitness Over Generations')
    plt.show()

# PLOT 3
def plot_fitness3(generations3, GA_data, PSO_data, ylabel, title, label_GA='GA', label_PSO='PSO'):
    # Create a figure with a transparent background
    fig = plt.figure()
    fig.patch.set_facecolor('#8adcff')  # Figure background color
    fig.patch.set_alpha(0.3)            # Transparency

    plt.rcParams['font.family'] = ['Times New Roman']
    plt.rcParams['font.serif'] = ['Times New Roman']

    # Create an axis with a background
    ax = fig.add_subplot(111)
    ax.set_facecolor('#c8fafa')         # Axes background color
    ax.patch.set_alpha(1)               # Transparency

    # Plot GA data if provided
    if GA_data is not None:
        plt.plot(range(1, generations3 + 1), GA_data, color='#fc03ad', linestyle='-', linewidth=2, marker='o', markersize=2, label=label_GA)
    
    # Plot PSO data if provided
    if PSO_data is not None:
        plt.plot(range(1, generations3 + 1), PSO_data, color='#6f369e', linestyle='-', linewidth=2, marker='s', markersize=2, label=label_PSO)

    # Set labels and title
    ax.set_xlabel('Generation', fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    ax.set_title(title, fontsize=16)

    # Adding a legend
    plt.legend()

    # Display the plot
    plt.show()

# Usage:
plot_fitness3(generations3, GA3_best_fitness_per_generation_upper, PSO3_best_fitness_per_generation_upper, 'Best Upper Fitness', 'Best Upper Fitness Over Generations')
plot_fitness3(generations3, GA3_best_fitness_per_generation_upper, None, 'Best Upper Fitness', 'GA Best Upper Fitness Over Generations')
plot_fitness3(generations3, None, PSO3_best_fitness_per_generation_upper, 'Best Upper Fitness', 'PSO Best Upper Fitness Over Generations')
plot_fitness3(generations3, GA3_best_fitness_per_generation_lower, PSO3_best_fitness_per_generation_lower, 'Best Lower Fitness', 'Best Lower Fitness Over Generations')
plot_fitness3(generations3, GA3_best_fitness_per_generation_lower, None, 'Best Lower Fitness', 'GA Best Lower Fitness Over Generations')
plot_fitness3(generations3, None, PSO3_best_fitness_per_generation_lower, 'Best Lower Fitness', 'PSO Best Lower Fitness Over Generations')


# POP_SIZE = 30, GENERATIONS = 150
# GA 4
pop_size4 = 30
generations4 = 150

if pop_size4 and generations4:
    # Run the genetic algorithm
    GA4_P, GA4_Q, GA4_SP, GA4_best_upper_fitness, GA4_best_lower_fitness, GA4_best_fitness_per_generation_upper, GA4_best_fitness_per_generation_lower, RE4G, IC4G, CS4G, W_L4G, SHIPPING_L4G, W_U4G, P_Cost4G, SHIPPING_U4G, HOLDING4G = genetic_algorithm(pop_size4, generations4)
    
    # Print the best solutions and costs
    print(f'Best solution P: {GA4_P}, Best solution Q: {GA4_Q}, Best solution SP: {GA4_SP}, Outer Fitness: {GA4_best_upper_fitness}, Inner Fitness: {GA4_best_lower_fitness}')
    print(f'RE Cost: {RE4G}, IC Cost: {IC4G}, CS Cost: {CS4G}, W_L Cost: {W_L4G}, SHIPPING_L Cost: {SHIPPING_L4G}, W_U Cost: {W_U4G}, P Cost: {P_Cost4G}, SHIPPING_U Cost: {SHIPPING_U4G}, HOLDING Cost: {HOLDING4G}')

    # Calculate and print the best inventory solutions
    GA4_IP = inventory_manufacturer(GA4_P, GA4_Q)
    print('Best Solution IP:', GA4_IP)

    GA4_IR = inventory_retailer(GA4_Q, GA4_SP)
    print('Best Solution IR:', GA4_IR)

    # Plotting the fitness over generations
    plt.plot(range(1, generations4 + 1), GA4_best_fitness_per_generation_upper)
    plt.xlabel('Generation')
    plt.ylabel('Best Upper Fitness')
    plt.title('Best Upper Fitness Over Generations')
    plt.show()

    plt.plot(range(1, generations4 + 1), GA4_best_fitness_per_generation_lower)
    plt.xlabel('Generation')
    plt.ylabel('Best Lower Fitness')
    plt.title('Best Lower Fitness Over Generations')
    plt.show()

# PSO 4
if pop_size4 and generations4:
    # Run the PSO algorithm
    PSO4_P, PSO4_Q, PSO4_SP, PSO4_best_upper_fitness, PSO4_best_lower_fitness, PSO4_best_fitness_per_generation_upper, PSO4_best_fitness_per_generation_lower, RE4PSO, IC4PSO, CS4PSO, W_L4PSO, SHIPPING_L4PSO, W_U4PSO, P4PSO, SHIPPING_U4PSO, HOLDING4PSO = pso(pop_size4, generations4)
    
    # Print the best solutions and costs
    print(f'Best solution P: {PSO4_P}')
    print(f'Best solution Q: {PSO4_Q}')
    print(f'Best solution SP: {PSO4_SP}')
    print(f'Outer Fitness: {PSO4_best_upper_fitness}')
    print(f'Inner Fitness: {PSO4_best_lower_fitness}')
    
    print(f"RE Cost: {RE4PSO}, IC Cost: {IC4PSO}, CS Cost: {CS4PSO}, W_L Cost: {W_L4PSO}, SHIPPING_L Cost: {SHIPPING_L4PSO}, W_U Cost: {W_U4PSO}, P Cost: {P4PSO}, SHIPPING_U Cost: {SHIPPING_U4PSO}, HOLDING Cost: {HOLDING4PSO}")
    
    # Calculate and print the best inventory solutions
    PSO4_IP = inventory_manufacturer(PSO4_P, PSO4_Q)
    print('Best Solution IP:', PSO4_IP)

    PSO4_IR = inventory_retailer(PSO4_Q, PSO4_SP)
    print('Best Solution IR:', PSO4_IR)

    # Plotting the fitness over generations
    plt.plot(range(1, generations4 + 1), PSO4_best_fitness_per_generation_upper)
    plt.xlabel('Generation')
    plt.ylabel('Best Upper Fitness')
    plt.title('Best Upper Fitness Over Generations')
    plt.show()

    plt.plot(range(1, generations4 + 1), PSO4_best_fitness_per_generation_lower)
    plt.xlabel('Generation')
    plt.ylabel('Best Lower Fitness')
    plt.title('Best Lower Fitness Over Generations')
    plt.show()


# PLOT 4
def plot_fitness4(generations4, GA_data, PSO_data, ylabel, title, label_GA='GA', label_PSO='PSO'):
    # Create a figure with a transparent background
    fig = plt.figure()
    fig.patch.set_facecolor('#8adcff')  # Figure background color
    fig.patch.set_alpha(0.3)            # Transparency

    plt.rcParams['font.family'] = ['Times New Roman']
    plt.rcParams['font.serif'] = ['Times New Roman']

    # Create an axis with a background
    ax = fig.add_subplot(111)
    ax.set_facecolor('#c8fafa')         # Axes background color
    ax.patch.set_alpha(1)               # Transparency

    # Plot GA data if provided
    if GA_data is not None:
        plt.plot(range(1, generations4 + 1), GA_data, color='#fc03ad', linestyle='-', linewidth=2, marker='o', markersize=2, label=label_GA)
    
    # Plot PSO data if provided
    if PSO_data is not None:
        plt.plot(range(1, generations4 + 1), PSO_data, color='#6f369e', linestyle='-', linewidth=2, marker='s', markersize=2, label=label_PSO)

    # Set labels and title
    ax.set_xlabel('Generation', fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    ax.set_title(title, fontsize=16)

    # Adding a legend
    plt.legend()

    # Display the plot
    plt.show()

# Usage:
plot_fitness4(generations4, GA4_best_fitness_per_generation_upper, PSO4_best_fitness_per_generation_upper, 'Best Upper Fitness', 'Best Upper Fitness Over Generations')
plot_fitness4(generations4, GA4_best_fitness_per_generation_upper, None, 'Best Upper Fitness', 'GA Best Upper Fitness Over Generations')
plot_fitness4(generations4, None, PSO4_best_fitness_per_generation_upper, 'Best Upper Fitness', 'PSO Best Upper Fitness Over Generations')
plot_fitness4(generations4, GA4_best_fitness_per_generation_lower, PSO4_best_fitness_per_generation_lower, 'Best Lower Fitness', 'Best Lower Fitness Over Generations')
plot_fitness4(generations4, GA4_best_fitness_per_generation_lower, None, 'Best Lower Fitness', 'GA Best Lower Fitness Over Generations')
plot_fitness4(generations4, None, PSO4_best_fitness_per_generation_lower, 'Best Lower Fitness', 'PSO Best Lower Fitness Over Generations')


# POP_SIZE = 50, GENERATIONS = 50
# GA 5
pop_size5 = 50
generations5 = 50

if pop_size5 and generations5:
    # Run the genetic algorithm
    GA5_P, GA5_Q, GA5_SP, GA5_best_upper_fitness, GA5_best_lower_fitness, GA5_best_fitness_per_generation_upper, GA5_best_fitness_per_generation_lower, RE5G, IC5G, CS5G, W_L5G, SHIPPING_L5G, W_U5G, P_Cost5G, SHIPPING_U5G, HOLDING5G = genetic_algorithm(pop_size5, generations5)
    
    # Print the best solutions and costs
    print(f'Best solution P: {GA5_P}, Best solution Q: {GA5_Q}, Best solution SP: {GA5_SP}, Outer Fitness: {GA5_best_upper_fitness}, Inner Fitness: {GA5_best_lower_fitness}')
    print(f'RE Cost: {RE5G}, IC Cost: {IC5G}, CS Cost: {CS5G}, W_L Cost: {W_L5G}, SHIPPING_L Cost: {SHIPPING_L5G}, W_U Cost: {W_U5G}, P Cost: {P_Cost5G}, SHIPPING_U Cost: {SHIPPING_U5G}, HOLDING Cost: {HOLDING5G}')

    # Calculate and print the best inventory solutions
    GA5_IP = inventory_manufacturer(GA5_P, GA5_Q)
    print('Best Solution IP:', GA5_IP)

    GA5_IR = inventory_retailer(GA5_Q, GA5_SP)
    print('Best Solution IR:', GA5_IR)

    # Plotting the fitness over generations
    plt.plot(range(1, generations5 + 1), GA5_best_fitness_per_generation_upper)
    plt.xlabel('Generation')
    plt.ylabel('Best Upper Fitness')
    plt.title('Best Upper Fitness Over Generations')
    plt.show()

    plt.plot(range(1, generations5 + 1), GA5_best_fitness_per_generation_lower)
    plt.xlabel('Generation')
    plt.ylabel('Best Lower Fitness')
    plt.title('Best Lower Fitness Over Generations')
    plt.show()


# PSO 5

if pop_size5 and generations5:
    # Run the PSO algorithm
    PSO5_P, PSO5_Q, PSO5_SP, PSO5_best_upper_fitness, PSO5_best_lower_fitness, PSO5_best_fitness_per_generation_upper, PSO5_best_fitness_per_generation_lower, RE5PSO, IC5PSO, CS5PSO, W_L5PSO, SHIPPING_L5PSO, W_U5PSO, P5PSO, SHIPPING_U5PSO, HOLDING5PSO = pso(pop_size5, generations5)
    
    # Print the best solutions and costs
    print(f'Best solution P: {PSO5_P}')
    print(f'Best solution Q: {PSO5_Q}')
    print(f'Best solution SP: {PSO5_SP}')
    print(f'Outer Fitness: {PSO5_best_upper_fitness}')
    print(f'Inner Fitness: {PSO5_best_lower_fitness}')
    
    print(f"RE Cost: {RE5PSO}, IC Cost: {IC5PSO}, CS Cost: {CS5PSO}, W_L Cost: {W_L5PSO}, SHIPPING_L Cost: {SHIPPING_L5PSO}, W_U Cost: {W_U5PSO}, P Cost: {P5PSO}, SHIPPING_U Cost: {SHIPPING_U5PSO}, HOLDING Cost: {HOLDING5PSO}")
    
    # Calculate and print the best inventory solutions
    PSO5_IP = inventory_manufacturer(PSO5_P, PSO5_Q)
    print('Best Solution IP:', PSO5_IP)

    PSO5_IR = inventory_retailer(PSO5_Q, PSO5_SP)
    print('Best Solution IR:', PSO5_IR)

    # Plotting the fitness over generations
    plt.plot(range(1, generations5 + 1), PSO5_best_fitness_per_generation_upper)
    plt.xlabel('Generation')
    plt.ylabel('Best Upper Fitness')
    plt.title('Best Upper Fitness Over Generations')
    plt.show()

    plt.plot(range(1, generations5 + 1), PSO5_best_fitness_per_generation_lower)
    plt.xlabel('Generation')
    plt.ylabel('Best Lower Fitness')
    plt.title('Best Lower Fitness Over Generations')
    plt.show()

# PLOT 5
def plot_fitness5(generations5, GA_data, PSO_data, ylabel, title, label_GA='GA', label_PSO='PSO'):
    # Create a figure with a transparent background
    fig = plt.figure()
    fig.patch.set_facecolor('#8adcff')  # Figure background color
    fig.patch.set_alpha(0.3)            # Transparency

    plt.rcParams['font.family'] = ['Times New Roman']
    plt.rcParams['font.serif'] = ['Times New Roman']

    # Create an axis with a background
    ax = fig.add_subplot(111)
    ax.set_facecolor('#c8fafa')         # Axes background color
    ax.patch.set_alpha(1)               # Transparency

    # Plot GA data if provided
    if GA_data is not None:
        plt.plot(range(1, generations5 + 1), GA_data, color='#fc03ad', linestyle='-', linewidth=2, marker='o', markersize=2, label=label_GA)
    
    # Plot PSO data if provided
    if PSO_data is not None:
        plt.plot(range(1, generations5 + 1), PSO_data, color='#6f369e', linestyle='-', linewidth=2, marker='s', markersize=2, label=label_PSO)

    # Set labels and title
    ax.set_xlabel('Generation', fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    ax.set_title(title, fontsize=16)

    # Adding a legend
    plt.legend()

    # Display the plot
    plt.show()

# Usage:
plot_fitness5(generations5, GA5_best_fitness_per_generation_upper, PSO5_best_fitness_per_generation_upper, 'Best Upper Fitness', 'Best Upper Fitness Over Generations')
plot_fitness5(generations5, GA5_best_fitness_per_generation_upper, None, 'Best Upper Fitness', 'GA Best Upper Fitness Over Generations')
plot_fitness5(generations5, None, PSO5_best_fitness_per_generation_upper, 'Best Upper Fitness', 'PSO Best Upper Fitness Over Generations')
plot_fitness5(generations5, GA5_best_fitness_per_generation_lower, PSO5_best_fitness_per_generation_lower, 'Best Lower Fitness', 'Best Lower Fitness Over Generations')
plot_fitness5(generations5, GA5_best_fitness_per_generation_lower, None, 'Best Lower Fitness', 'GA Best Lower Fitness Over Generations')
plot_fitness5(generations5, None, PSO5_best_fitness_per_generation_lower, 'Best Lower Fitness', 'PSO Best Lower Fitness Over Generations')


# POP_SIZE = 50, GENERATIONS = 150
# GA 6
pop_size6 = 50
generations6 = 150

if pop_size6 and generations6:
    # Run the genetic algorithm
    GA6_P, GA6_Q, GA6_SP, GA6_best_upper_fitness, GA6_best_lower_fitness, GA6_best_fitness_per_generation_upper, GA6_best_fitness_per_generation_lower, RE6G, IC6G, CS6G, W_L6G, SHIPPING_L6G, W_U6G, P_Cost6G, SHIPPING_U6G, HOLDING6G = genetic_algorithm(pop_size6, generations6)
    
    # Print the best solutions and costs
    print(f'Best solution P: {GA6_P}, Best solution Q: {GA6_Q}, Best solution SP: {GA6_SP}, Outer Fitness: {GA6_best_upper_fitness}, Inner Fitness: {GA6_best_lower_fitness}')
    print(f'RE Cost: {RE6G}, IC Cost: {IC6G}, CS Cost: {CS6G}, W_L Cost: {W_L6G}, SHIPPING_L Cost: {SHIPPING_L6G}, W_U Cost: {W_U6G}, P Cost: {P_Cost6G}, SHIPPING_U Cost: {SHIPPING_U6G}, HOLDING Cost: {HOLDING6G}')

    # Calculate and print the best inventory solutions
    GA6_IP = inventory_manufacturer(GA6_P, GA6_Q)
    print('Best Solution IP:', GA6_IP)

    GA6_IR = inventory_retailer(GA6_Q, GA6_SP)
    print('Best Solution IR:', GA6_IR)

    # Plotting the fitness over generations
    plt.plot(range(1, generations6 + 1), GA6_best_fitness_per_generation_upper)
    plt.xlabel('Generation')
    plt.ylabel('Best Upper Fitness')
    plt.title('Best Upper Fitness Over Generations')
    plt.show()

    plt.plot(range(1, generations6 + 1), GA6_best_fitness_per_generation_lower)
    plt.xlabel('Generation')
    plt.ylabel('Best Lower Fitness')
    plt.title('Best Lower Fitness Over Generations')
    plt.show()


# PSO 6

if pop_size6 and generations6:
    # Run the PSO algorithm
    PSO6_P, PSO6_Q, PSO6_SP, PSO6_best_upper_fitness, PSO6_best_lower_fitness, PSO6_best_fitness_per_generation_upper, PSO6_best_fitness_per_generation_lower, RE6PSO, IC6PSO, CS6PSO, W_L6PSO, SHIPPING_L6PSO, W_U6PSO, P6PSO, SHIPPING_U6PSO, HOLDING6PSO = pso(pop_size6, generations6)

    # Print the best solutions and costs
    print(f'Best solution P: {PSO6_P}')
    print(f'Best solution Q: {PSO6_Q}')
    print(f'Best solution SP: {PSO6_SP}')
    print(f'Outer Fitness: {PSO6_best_upper_fitness}')
    print(f'Inner Fitness: {PSO6_best_lower_fitness}')
    
    print(f"RE Cost: {RE6PSO}, IC Cost: {IC6PSO}, CS Cost: {CS6PSO}, W_L Cost: {W_L6PSO}, SHIPPING_L Cost: {SHIPPING_L6PSO}, W_U Cost: {W_U6PSO}, P Cost: {P6PSO}, SHIPPING_U Cost: {SHIPPING_U6PSO}, HOLDING Cost: {HOLDING6PSO}")

    # Calculate and print the best inventory solutions
    PSO6_IP = inventory_manufacturer(PSO6_P, PSO6_Q)
    print('Best Solution IP:', PSO6_IP)

    PSO6_IR = inventory_retailer(PSO6_Q, PSO6_SP)
    print('Best Solution IR:', PSO6_IR)

    # Plotting the fitness over generations
    plt.plot(range(1, generations6 + 1), PSO6_best_fitness_per_generation_upper)
    plt.xlabel('Generation')
    plt.ylabel('Best Upper Fitness')
    plt.title('Best Upper Fitness Over Generations')
    plt.show()

    plt.plot(range(1, generations6 + 1), PSO6_best_fitness_per_generation_lower)
    plt.xlabel('Generation')
    plt.ylabel('Best Lower Fitness')
    plt.title('Best Lower Fitness Over Generations')
    plt.show()


# PLOT 6

def plot_fitness6(generations6, GA_data, PSO_data, ylabel, title, label_GA='GA', label_PSO='PSO'):
    # Create a figure with a transparent background
    fig = plt.figure()
    fig.patch.set_facecolor('#8adcff')  # Figure background color
    fig.patch.set_alpha(0.3)            # Transparency

    plt.rcParams['font.family'] = ['Times New Roman']
    plt.rcParams['font.serif'] = ['Times New Roman']

    # Create an axis with a background
    ax = fig.add_subplot(111)
    ax.set_facecolor('#c8fafa')         # Axes background color
    ax.patch.set_alpha(1)               # Transparency

    # Plot GA data if provided
    if GA_data is not None:
        plt.plot(range(1, generations6 + 1), GA_data, color='#fc03ad', linestyle='-', linewidth=2, marker='o', markersize=2, label=label_GA)
    
    # Plot PSO data if provided
    if PSO_data is not None:
        plt.plot(range(1, generations6 + 1), PSO_data, color='#6f369e', linestyle='-', linewidth=2, marker='s', markersize=2, label=label_PSO)

    # Set labels and title
    ax.set_xlabel('Generation', fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    ax.set_title(title, fontsize=16)

    # Adding a legend
    plt.legend()

    # Display the plot
    plt.show()

# Usage:
plot_fitness6(generations6, GA6_best_fitness_per_generation_upper, PSO6_best_fitness_per_generation_upper, 'Best Upper Fitness', 'Best Upper Fitness Over Generations')
plot_fitness6(generations6, GA6_best_fitness_per_generation_upper, None, 'Best Upper Fitness', 'GA Best Upper Fitness Over Generations')
plot_fitness6(generations6, None, PSO6_best_fitness_per_generation_upper, 'Best Upper Fitness', 'PSO Best Upper Fitness Over Generations')
plot_fitness6(generations6, GA6_best_fitness_per_generation_lower, PSO6_best_fitness_per_generation_lower, 'Best Lower Fitness', 'Best Lower Fitness Over Generations')
plot_fitness6(generations6, GA6_best_fitness_per_generation_lower, None, 'Best Lower Fitness', 'GA Best Lower Fitness Over Generations')
plot_fitness6(generations6, None, PSO6_best_fitness_per_generation_lower, 'Best Lower Fitness', 'PSO Best Lower Fitness Over Generations')



