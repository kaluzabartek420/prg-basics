def bubbleSort(arr):
    n = len(arr)
    for i in range (n-1):
        for j in range (n-i-2):
            if arr[j] > arr[j+1]:
                x = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = x
    return arr

if __name__ == "__main__":
    car_fuel_consumption = [7.2, 6.8, 7.5, 7.0, 7.1, 6.9, 7.3]
    bank_transactions = [-150, -20, 300, -45, -60, 500, -120]
    
    print(car_fuel_consumption)
    print(bubbleSort(car_fuel_consumption))
    print(bank_transactions)
    print(bubbleSort(bank_transactions))