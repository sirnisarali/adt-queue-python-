#Global Variables
queue = [0] * 5
frontPtr = 0
rearPtr = -1
queueFull = 5
queueLen = 0

def Enqueue(item):
    global queueLen, rearPtr
    if queueLen < queueFull:
        if rearPtr < len(queue)-1:
            rearPtr += 1
        else:
            rearPtr = 0
        queueLen += 1
        queue[rearPtr] = item
        print("Value is Enqueued..")
    else:
        print("Queue is full, cannot enqueue..")

def DeQueue():
    global queueLen, frontPtr
    if queueLen ==0:
        print("Queue is empty, cannot dequeue..")
    else:
        item = queue[frontPtr]
        queue[frontPtr] = 0
        print("Value is dequeued...")
        if frontPtr == len(queue)-1:
            frontPtr = 0
        else:
            frontPtr += 1
    queueLen -= 1

def printQueue():
    for i in range(5):
        print(queue[i])

def main():
    print("Queue Menu")
    print("1. Enqueue 2. DeQueue 3. Print   4. Quit")
    choice = int(input("Enter your choice:"))
    while choice != 4:
        if choice == 1:
            item = int(input("Enter a value for Queue:"))
            Enqueue(item)
        elif choice == 2:
            DeQueue()
        elif choice == 3:
            printQueue()
        else:
            print("invalid choice..")

        print("1. Enqueue 2. DeQueue 3. Print   4. Quit")
        choice = int(input("Enter your choice:"))


if __name__=="__main__":
    main()