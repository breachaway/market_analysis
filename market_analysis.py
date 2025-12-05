

import matplotlib.pyplot as plt
import random
from datetime import datetime, timedelta

def generate_mock_data(days=30):
    base_price = 150.0
    dates = [datetime.today() - timedelta(days=x) for x in range(days)]
    dates.reverse()
    prices = []
    
    for _ in range(days):
        change = random.uniform(-5.0, 5.5)
        base_price += change
        prices.append(max(0, base_price))
        
    return dates, prices

def calculate_moving_average(data, window_size=5):
    moving_averages = []
    for i in range(len(data)):
        if i < window_size - 1:
            moving_averages.append(None)
        else:
            window = data[i - window_size + 1 : i + 1]
            moving_averages.append(sum(window) / window_size)
    return moving_averages

def main():
    dates, prices = generate_mock_data(60)
    ma_short = calculate_moving_average(prices, 5)
    ma_long = calculate_moving_average(prices, 20)

    plt.figure(figsize=(12, 6))
    plt.title("Mock Market Data Analysis (No Frameworks)")
    
    # Основной график цены
    plt.plot(dates, prices, label='Closing Price', color='black', alpha=0.5)
    
    # Скользящие средние
    plt.plot(dates, ma_short, label='5-Day MA', color='blue', linestyle='--')
    plt.plot(dates, ma_long, label='20-Day MA', color='red', linestyle='--')

    plt.xlabel('Date')
    plt.ylabel('Price ($)')
    plt.legend()
    plt.grid(True)
    
    output_file = 'market_chart.png'
    plt.savefig(output_file)
    print(f"Chart saved to {output_file}")

if __name__ == "__main__":
    main()
