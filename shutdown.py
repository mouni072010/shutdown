def shutdown():
    print("Prepareing the shut down system...")
    
    que1 = input("Are you sure you want to shut down? (y/n): ").lower()
    que2 = input("Have you saved all your work? (y/n): ").lower()
    que3 = input("Do you really want to proceed? (y/n): ").lower()
    
    if que1 == "y" and que2 == "y" and que3 == "y" :
        print("Your system is shutting down....")
        
    else:
        print("Shutdown cancelled")
        
        
shutdown()
        
