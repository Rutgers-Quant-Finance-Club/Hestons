from models.blackscholes import BlackScholes

if __name__ == "__main__":
    # Test Paremeters
    S = 100.0
    K = 100.0
    T = 0.5
    r = 0.0
    sigma = 0.2

    bs_model = BlackScholes(S, K, T, r, sigma)
    bs_price = bs_model.call_price()
    
    print(f"Black-Scholes Call Option Price: ${bs_price:.4f}")