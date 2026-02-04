'''
Problem Description:

As an analyst at a Investment Bank, you have to develop a python program that 
provides an in-depth analysis for option pricing and assessing risk. The program 
must include the Black-Scholes model for calculating the option price, Monte Carlo 
simulation for stochastic modeling, sensitivity analysis for risk assessment, 
and interest rate analysis to evaluate the impact of rate changes on the option. 
The program will input data from the respective input file, which consists of 
(S: Current stock price; K: Option strike price; T: Time to maturity in years; 
r: Risk-free rate; vol: Volatility of the underlying stock), and an output file 
to display the results. 

So, in all, the main objective of the program is to calculate the option price
using both Black-Scholes and Monte Carlo, then using the Black-Scholes option
price to assess the difference in price due to changes in volatility and interest
rate.

'''

# import the necessary modules for the program
from turtle import Turtle
import math
import random

# Function to calculate the Black-Scholes option price
def black_scholes(call_put, S, K, T, r, vol):
    # Calculate the probability factor on the option price
    d1 = (math.log(S / K) + (r + 0.5 * vol ** 2) * T) / (vol * math.sqrt(T))
    # Calculate the second probability factor by subtracting the discounted exersize payment
    d2 = d1 - vol * math.sqrt(T)
    
    # Determine whether the function should be calculated in terms of a call or put 
    if call_put == "call":
        # Calculating the Black-Scholes equation for call option
        option_price = S * normal_cdf(d1) - K * math.exp(-r * T) * normal_cdf(d2)
    elif call_put == "put":
        # Calculating the Black-Scholes equation for put option
        option_price = K * math.exp(-r * T) * normal_cdf(-d2) - S * normal_cdf(-d1)
    else:
        option_price = None
    
    return option_price

# Function used to calculate the cumulative distribution function, which will be used in the Black-Scholes pricing model
def normal_cdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))

# Function for performing the Monte-Carlo simulation on the option
def monte_carlo(call_put, S, K, T, r, vol, num_sims):
    option_prices = []
    sim_count = 0
    
    # Simulations to generate random stock prices
    while sim_count < num_sims:
        # Generate a random variable from the standard normal distribution
        z = random.normalvariate(0, 1)
        # Stock Price at Maturity using the Black-Scholes Model
        ST = S * math.exp((r - 0.5 * vol ** 2) * T + vol * math.sqrt(T) * z)
        
        if call_put == "call":
            payoff = max(ST - K, 0)
        elif call_put == "put":
            payoff = max(K - ST, 0)
        else:
            payoff = None
        
        option_prices.append(math.exp(-r * T) * payoff)
        sim_count += 1
    
    average_price = sum(option_prices) / num_sims
    return average_price

# Function to perform sensitivity analysis using previous values, along with consideration of parameter value and name
def sensitivity_analysis(call_put, S, K, T, r, vol, par_values, par_name):
    results = []
    
    # Looping through parameter values to calculate option prices
    for value in par_values:
        # Update the paramter to test the sensitivity on the option price
        if par_name == "S":
            S = value
        elif par_name == "K":
            K = value
        elif par_name == "T":
            T = value
        elif par_name == "r":
            r = value
        elif par_name == "vol":
            vol = value
        
        option_price = black_scholes(call_put, S, K, T, r, vol)
        results.append((value, option_price))
    
    return results

# Function to perform interest rate analysis on the option pricing model
def interest_rate_analysis(call_put, S, K, T, r_values, vol):
    results = []
    
    # Replace original r (rate) with i to perform different scenarios for the interest rates
    for i in r_values:
        option_price = black_scholes(call_put, S, K, T, i, vol)
        results.append((i, option_price))
    
    return results

# Reading input from the respective input file
def read_input(file_path):
    with open(file_path, 'r') as file:
        lines = file.readlines()
    
    # Extracting the respective parameters from the input file
    S, K, T, r, vol = [float(value) for value in lines[0].split()]
    call_put = lines[1].strip()
    
    return call_put, S, K, T, r, vol

# Function to write output to a file
def write_output(file_path, interest_rate_results, option_price_bs, option_price_mc, sensitivity_results=None):
    with open(file_path, 'w') as file:
        file.write(f"Black-Scholes Option Price: {option_price_bs}\n")
        file.write(f"Monte Carlo Option Price: {option_price_mc}\n")
        file.write("Interest Rate Analysis:\n")
        for result in interest_rate_results:
            file.write(f"Interest Rate: {result[0]}, Option Price: {result[1]}\n")

        if sensitivity_results is not None:
            file.write("Sensitivity Analysis (vol):\n")
            for result in sensitivity_results:
                file.write(f"vol: {result[0]}, Option Price: {result[1]}\n")

# Printing the function
if __name__ == "__main__":
    # Read input from file
    input_file_path = "call_put_input.txt"
    call_put, S, K, T, r, vol = read_input(input_file_path)

    # Black-Scholes option pricing
    option_price_bs = black_scholes(call_put, S, K, T, r, vol)
    print(f"Black-Scholes Option Price: {option_price_bs}")

    # Monte Carlo simulation, using 1000 as a set value for the simulation to gather option prices from 1000 simulations
    num_sims = 2000
    option_price_mc = monte_carlo(call_put, S, K, T, r, vol, num_sims)
    print(f"Monte Carlo Option Price: {option_price_mc}")

    # Sensitivity analysis on volatility to test different sensitivity scenarios
    vol_values = [0.01, 0.02, 0.03, 0.04, 0.05]
    sensitivity_results = sensitivity_analysis(call_put, S, K, T, r, vol, vol_values, "vol")
    print("Sensitivity Analysis (volatility):")
    for result in sensitivity_results:
        print(f"Volatility Factor: {result[0]}, Option Price: {result[1]}")

    # Interest rate analysis, using different r-values to test different scenarios
    r_values = [0.01, 0.02, 0.03, 0.04, 0.05]
    interest_rate_results = interest_rate_analysis(call_put, S, K, T, r_values, vol)
    print("Interest Rate Analysis:")
    for result in interest_rate_results:
        print(f"Interest Rate: {result[0]}, Option Price: {result[1]}")

    # Write output to file, displaying all the main data throughout the program
    output_file_path = "cps109_a1_output.txt"
    write_output(output_file_path, interest_rate_results, option_price_bs, option_price_mc, sensitivity_results)