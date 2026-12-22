order_queue = []

n = int(input("How many orders do you want to enter? "))

if n <= 0:
    print("No orders entered. The queue is empty.")

else:
    for i in range(1, n + 1):
        while True:
            food = input(f"Enter food order {i}: ").strip()

            if food == "" or food.isdigit():
                print("Invalid input! Please enter a food name.")
            else:
                break

        order_queue.append(food)

    print("\nInitial Order Queue:", order_queue)

    while len(order_queue) > 0:
        completed_order = order_queue.pop(0)
        print("Completed Order (FIFO):", completed_order)

    print("\nAll Orders Completed!")
    print("Thank You For Visiting!")