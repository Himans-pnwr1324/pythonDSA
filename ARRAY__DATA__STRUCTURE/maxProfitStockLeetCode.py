def max_profit(prices):
    buy = 0
    sell = 1
    max_profit = 0

    while sell < len(prices):
        if prices[buy] < prices[sell]:
            profit = prices[sell] - prices[buy]
            # max function to compare with previous max profit or not if not then update max_profit else keep it same
            max_profit = max(max_profit, profit)
        else:
            # just to keep going in loop can do anything ->>> either 'pass' , buy = sell , or loss = buy - sell
            buy = sell # most logicall here if asked only profit then

        sell = sell + 1 # keep moving sell to sell other prices
    return max_profit

if __name__ =="__main__":
    prices = [7,1,5,3,6,4]
    x = max_profit(prices)
    print(f"The maximum profit after selling = {x}")

"""def findMaxProfit(prices):
    min_price = float('inf')
    max_profit = 0

    for price in prices:
        if price < min_price:
            min_price = price
        else:
            current_profit = price - min_price
            if current_profit > max_profit:
                max_profit = current_profit

    return max_profit
    
############ pythonic code #########

def findMaxProfit(prices):
    min_price = float('inf')
    max_profit = 0
    
    for price in prices:
        min_price = min(min_price, price)
        max_profit = max(max_profit, price - min_price)
        
    return max_profit

"""