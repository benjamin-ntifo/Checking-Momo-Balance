def check_momo_balance():
    # Configuration
    SECRET_PIN = "2345"
    account_balance = "GHS 1,250.00"  # Example balance
    
    print("--- MTN Mobile Money Simulation ---")
    
    # Step 1: Initial Service Dial
    ussd_code = input("Dial USSD Code (e.g., *170#): ")
    
    if ussd_code != "*170#":
        print("Unknown Application.")
        return

    # Step 2: Main Menu
    print("\nMTN Mobile Money")
    print("1) Transfer Money")
    print("2) MoMoPay & Pay Bill")
    print("3) Airtime & Bundles")
    print("4) Allow Cash Out")
    print("5) Financial Services")
    print("6) My Wallet")
    
    choice = input("\nEnter choice: ")

    # Step 3: Wallet Menu
    if choice == "6":
        print("\nMy Wallet")
        print("1) Check Balance")
        print("2) Check Account Status")
        print("3) My Approvals")
        print("4) Report Fraud")
        print("5) Change PIN")
        
        sub_choice = input("\nEnter choice: ")

        # Step 4: PIN Verification
        if sub_choice == "1":
            user_pin = input("\nEnter your 4-digit secret PIN: ")
            
            if user_pin == SECRET_PIN:
                print(f"\nYour current balance is {account_balance}.")
                print("Fee is GHS 0.00. Reference: 8829104.")
            else:
                print("\nInvalid PIN. Please try again.")
        else:
            print("\nOption not implemented in this simulation.")
            
    else:
        print("\nThis simulation only supports 'My Wallet' (Option 6) -> 'Check Balance' (Option 1).")

if __name__ == "__main__":
    check_momo_balance()